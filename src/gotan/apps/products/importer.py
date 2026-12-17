from collections import defaultdict
from io import BytesIO
from urllib.parse import urlencode

import requests
from django.conf import settings
from django.core.files.images import ImageFile
from django.db import transaction
from wagtail.images.models import Image
from wagtail.models import Collection

from .models import Nutrion, NutrionType, Product, ProductImage, ProductItem

AVAILABLE_LANGUAGE_CODES = [code for code, _ in settings.LANGUAGES if code not in ['de', 'it']]

IMAGE_EXTENSIONS = [
    'png',
    'jpg',
    'jpeg',
]


class InvalidStatusCode(Exception):
    pass


class ProductImporter:
    def __init__(self):
        _config = settings.PIM_API_CONFIG

        self.api_url = _config['API_URL']
        self.api_version = _config['API_VERSION']
        self.api_key = _config['API_KEY']
        self.channels = _config['CHANNELS']
        self.channel_themes = _config['CHANNEL_THEMES']
        self.allergen_threshold = _config['ALLERGEN_THRESHOLD']
        self.seen_objects = defaultdict(set)
        self.language_lookup = _config['LANGUAGE_CODE_LOOKUP']
        self.language_map = _config['PIM_LANGUAGE_TO_DB_LANGUAGE_MAPPING']

        self.cvl_mappings = {}
        self._map_cvl('Allergenen')

        # shows all imported/updated products per language
        self._handled_products = defaultdict(set)

    def _convert_language_for_pim(self, code):
        '''convert language code to PIM language code'''
        return self.language_lookup.get(code, code)

    def _convert_language_for_db(self, code):
        '''convert language code to database language code'''
        code = self.language_map.get(code, code)
        return code.replace('-', '_')

    def _import_nutrion_types(self):
        data = self._call_endpoint('model/cvls/NutritionType/values')
        for obj in data:
            key = obj['key']
            translations = obj['value']

            name_translations = {
                f'name_{self._convert_language_for_db(language)}': value
                for language, value in translations.items()
                if language in AVAILABLE_LANGUAGE_CODES
            }

            existing = NutrionType.objects.filter(key=key)
            if existing.exists():
                existing.update(**name_translations)
            else:
                NutrionType.objects.create(key=key, **name_translations)

    def _import_product_image(self, image_data, item):
        image_name = image_data['filename']
        image_url = image_data['url']
        pim_id = image_data['pim_id']

        raw_resource_data = self._call_endpoint(
            f'entities/{pim_id}/fieldvalues', fieldTypeIds='ResourceType, ResourceSubType'
        )
        resource_data = {result['fieldTypeId']: result['value'] for result in raw_resource_data}

        response = requests.get(image_url)
        if response.status_code != 200:
            raise InvalidStatusCode(response.status_code)

        image_file = ImageFile(file=BytesIO(response.content), name=image_name)
        image = Image(title=image_name, file=image_file)
        image.collection = self._get_or_create_image_collection()
        image.save()
        product_image, _ = ProductImage.objects.get_or_create(
            item=item,
            image=image,
            resource_type=resource_data['ResourceType'],
            resource_sub_type=resource_data['ResourceSubType'],
        )
        self.seen_objects[ProductImage].add(product_image.pk)

    def _get_or_create_image_collection(self):
        if not hasattr(self, '_image_collection'):
            root = Collection.objects.get(depth=1)
            try:
                self._image_collection = root.get_children().get(name='Products')
            except Collection.DoesNotExist:
                self._image_collection = root.add_child(name='Products')

        return self._image_collection

    def _clean_unused_product_images(self, batch=1000):
        products_collection = self._get_or_create_image_collection()
        in_use_images = ProductImage.objects.values_list('image', flat=True).distinct()
        unused_images = (
            Image.objects.filter(collection=products_collection)
            .exclude(pk__in=in_use_images)
            .values_list('pk', flat=True)
        )
        Image.objects.filter(pk__in=unused_images[:batch]).delete()

    def _add_translated_data(self, dct, field_name, pim_data):
        if isinstance(pim_data, list) or isinstance(pim_data, tuple):
            results = defaultdict(list)
            for element in pim_data:
                for language, value in element.items():
                    results[language].append(value)

            pim_data = results

        for language_code, value in pim_data.items():
            if language_code in AVAILABLE_LANGUAGE_CODES:
                dct[f'{field_name}_{self._convert_language_for_db(language_code)}'] = value

    def _get_object_images(self, pim_id):
        media_data = self._call_endpoint(f'entities/{pim_id}/mediadetails')
        return [
            {
                'filename': obj['fileName'],
                'url': obj['url'],
                'pim_id': obj['entityId'],
            }
            for obj in media_data
            if obj['extension'].lower() in IMAGE_EXTENSIONS
        ]

    def _map_cvl(self, name):
        allergen_key = 'Allergenen'

        self.cvl_mappings[name] = {
            entry['key']: entry['value'] for entry in self._call_endpoint(f'model/cvls/{name}/values')
        }

        truncated = {
            key: value
            for i, (key, value) in enumerate(self.cvl_mappings[allergen_key].items())
            if i < self.allergen_threshold
        }
        self.cvl_mappings[allergen_key] = truncated

    def _call_endpoint(self, endpoint, **kwargs):
        params = urlencode(kwargs)

        url = f'{self.api_url}api/{self.api_version}/{endpoint}'
        if params:
            url = '?'.join([url, params])
        headers = {'X-inRiver-APIKey': self.api_key, 'Accept': 'application/json'}
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.json()
        raise InvalidStatusCode(f'{response.status_code}: {response.content}')

    def _get_linked_elements(self, parent_id, type_id, direction='outbound'):
        item_links = self._call_endpoint(f'entities/{parent_id}/links', linkDirection=direction, linkTypeId=type_id)

        entity_ids = [link['targetEntityId' if direction == 'outbound' else 'sourceEntityId'] for link in item_links]

        return [self._get_object_details(entity_id) for entity_id in entity_ids]

    def _get_item_list(self, channel):
        item_ids = self._call_endpoint(f'channels/{channel}/entitylist', entityTypeId='Item')['entityIds']

        return [self._get_object_details(item_id) for item_id in item_ids]

    def _get_object_details(self, pim_id):
        data = self._call_endpoint(f'entities/{pim_id}/fieldvalues')
        flattened = {'pim_id': pim_id}
        for element in data:
            flattened[element['fieldTypeId']] = element['value']

        return flattened

    def _import_product(self, product, root_channel, language_code):
        pim_id = product['pim_id']
        if pim_id in self._handled_products[language_code]:
            return Product.objects.get(pim_id=pim_id)

        if product['ProductAllergensContains']:
            allergen_contains_data = {
                f'allergens_contains_{self._convert_language_for_db(language)}': [
                    self.cvl_mappings['Allergenen'][code][self._convert_language_for_pim(language)]
                    for code in product['ProductAllergensContains']
                    if code in self.cvl_mappings['Allergenen']
                ]
                for language in AVAILABLE_LANGUAGE_CODES
            }
        else:
            allergen_contains_data = {}

        if product['ProductAllergensMightContain']:
            allergen_might_contain_data = {
                f'allergens_might_contain_{self._convert_language_for_db(language)}': [
                    self.cvl_mappings['Allergenen'][code][self._convert_language_for_pim(language)]
                    for code in product['ProductAllergensMightContain']
                    if code in self.cvl_mappings['Allergenen']
                ]
                for language in AVAILABLE_LANGUAGE_CODES
            }
        else:
            allergen_might_contain_data = {}

        product_data = {f'available_for_language_{self._convert_language_for_db(language_code)}': True}
        self._add_translated_data(product_data, 'name', product['ProductDescriptionShort'])
        self._add_translated_data(product_data, 'ingredients', product['ProductIngredientDeclarationRT'])
        product_data.update(allergen_contains_data)
        product_data.update(allergen_might_contain_data)

        existing = Product.objects.filter(pim_id=pim_id)
        if existing.exists():
            existing.update(**product_data)
            product_obj = existing.first()
        else:
            product_obj = Product.objects.create(pim_id=pim_id, **product_data)

        self.seen_objects[Product].add(product_obj.pk)
        self._handled_products[language_code].add(pim_id)

        for position, nutrion in enumerate(self._get_linked_elements(pim_id, 'ProductNutrion')):
            self._import_nutrion(nutrion['pim_id'], product_obj, position)

        return product_obj

    def _import_nutrion(self, nutrion_id, parent_product, position):
        field_types = ['NutritionType', 'NutritionQuantityContained', 'NutritionQuantityUnitTypeBM']

        nutrion_data = self._call_endpoint(f'entities/{nutrion_id}/summary/fields', fieldTypeIds=','.join(field_types))
        mapped = {obj['fieldTypeId']: obj for obj in nutrion_data}

        nutrion_key = mapped['NutritionType']['value']
        nutrion_unit = mapped['NutritionQuantityUnitTypeBM']['displayValue']
        nutrion_quantity = mapped['NutritionQuantityContained']['displayValue']

        existing = Nutrion.objects.filter(
            product=parent_product, nutrion_type=NutrionType.objects.get(key=nutrion_key)
        )

        if existing.exists():
            existing.update(value=f'{nutrion_quantity} {nutrion_unit}', position=position)
            nutrion = existing.first()
        else:
            nutrion = Nutrion.objects.create(
                product=parent_product,
                nutrion_type=NutrionType.objects.get(key=nutrion_key),
                value=f'{nutrion_quantity} {nutrion_unit}',
                position=position,
            )
        self.seen_objects[Nutrion].add(nutrion.pk)

    def _import_item(self, item, root_channel, language_code):
        pim_id = item['pim_id']
        item_data = {
            f'available_for_language_{self._convert_language_for_db(language_code)}': True,
            'product_ean': item['itemEAN'],
        }

        product_data = self._get_linked_elements(pim_id, 'ProductItem', direction='inbound')[0]
        parent_product = self._import_product(product_data, root_channel, language_code)

        self._add_translated_data(item_data, 'name', item['ItemFullDescription'])
        self._add_translated_data(item_data, 'marketing_info', item['ItemMarketingInfo'])

        existing = ProductItem.objects.filter(product=parent_product, pim_id=pim_id)
        if existing.exists():
            existing.update(**item_data)
            item_obj = existing.first()
        else:
            item_obj = ProductItem.objects.create(product=parent_product, pim_id=pim_id, **item_data)

        theme = self.channel_themes[root_channel]
        if theme not in item_obj.available_for_themes:
            item_obj.available_for_themes.append(theme)
            item_obj.save()

        for image_data in self._get_object_images(pim_id):
            self._import_product_image(image_data, item_obj)

        self.seen_objects[ProductItem].add(item_obj.pk)

    def _import_items(self, root_channel, language_code, channel_id):
        ProductItem.objects.filter(
            available_for_themes__contains=[self.channel_themes[root_channel]], available_for_language=True
        ).update(**{f'available_for_language_{self._convert_language_for_db(language_code)}': False})

        Product.objects.filter(
            items__available_for_themes__contains=[self.channel_themes[root_channel]], available_for_language=True
        ).update(**{f'available_for_language_{self._convert_language_for_db(language_code)}': False})

        self._import_nutrion_types()
        items = self._get_item_list(channel_id)
        for item in items:
            self._import_item(item, root_channel, language_code)

    def do_import(self):
        self._clean_unused_product_images()

        with transaction.atomic():
            ProductItem.objects.update(available_for_themes=[])
            for root_channel, language_subset in self.channels.items():
                for language_code, channel_id in language_subset.items():
                    self._import_items(root_channel, language_code, channel_id)

            for model, seen_pks in self.seen_objects.items():
                queryset = model.objects.exclude(pk__in=seen_pks)
                # Manually created products/items (no pim_id) aren't tracked by the
                # importer and must never be wiped out by its cleanup pass.
                if model in (Product, ProductItem):
                    queryset = queryset.exclude(pim_id__isnull=True)
                elif model is ProductImage:
                    queryset = queryset.exclude(item__pim_id__isnull=True)
                elif model is Nutrion:
                    queryset = queryset.exclude(product__pim_id__isnull=True)
                queryset.delete()
