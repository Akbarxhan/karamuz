from core.models import Category


def main(request):
    return {
        "ctg": Category.objects.filter(is_menu=True)
    }
