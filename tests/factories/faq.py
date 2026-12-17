import factory

from gotan.apps.faq.models import FaqItem


class FaqItemFactory(factory.django.DjangoModelFactory):
    question = factory.Sequence(lambda n: "question-{}?".format(n))
    answer = factory.Sequence(lambda n: "answer-{}".format(n))
    ordering = 1

    class Meta:
        model = FaqItem
