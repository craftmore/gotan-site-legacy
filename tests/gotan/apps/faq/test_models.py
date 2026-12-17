import pytest

from gotan.apps.faq.models import FaqItem
from tests.factories.faq import FaqItemFactory


@pytest.mark.django_db
class TestFaqItemModel:
    def test_ordering(self):
        faq_item1 = FaqItemFactory(ordering=1)
        faq_item2 = FaqItemFactory(ordering=2)

        assert FaqItem.objects.all()[0] == faq_item1
        assert FaqItem.objects.all()[1] == faq_item2

    def test_str(self):
        faq_item1 = FaqItemFactory(question="What is the weather today?")

        assert str(faq_item1) == "What is the weather today?"

    testFaq = FaqItem(
        question_nl='<p>Is dit een vraag?</p>',
        question_en='<p>Is this a question?</p>',
        answer_nl='<p>Dit is het antwoord</p>',
        answer_en='<p>This is the answer</p>',
    )

    def test_strip_tag_without_spaces_no_tags(self):
        model_admin = FaqItem()
        result = model_admin.strip_tag_without_spaces('this line has no tags')
        assert result == 'this line has no tags'

    def test_strip_tag_without_spaces_starting_ending_tags(self):
        model_admin = FaqItem()
        result = model_admin.strip_tag_without_spaces('<p>this line has no tags</p>')
        assert result == 'this line has no tags'

    def test_strip_tag_without_spaces_mixed_tags(self):
        model_admin = FaqItem()
        result = model_admin.strip_tag_without_spaces('<p>this line</hr> has <h1>no</h1> tags')
        assert result == 'this line has no tags'

    def test_strip_tag_without_spaces_empty(self):
        model_admin = FaqItem()
        result = model_admin.strip_tag_without_spaces('')
        assert result == ''

    def test_strip_tag_without_spaces_space(self):
        model_admin = FaqItem()
        result = model_admin.strip_tag_without_spaces(' ')
        assert result == ' '

    def test_answer_value_default_language_en(self):
        result = self.testFaq.answer_value()
        assert result == 'This is the answer'

    def test_question_value_default_language_en(self):
        result = self.testFaq.question_value()
        assert result == 'Is this a question?'
