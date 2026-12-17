from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator


def get_result_paginator(queryset, paginate_by, current_page):
    paginator = Paginator(queryset, paginate_by)
    try:
        page = paginator.get_page(current_page)
    except PageNotAnInteger:
        page = paginator.get_page(1)
    except EmptyPage:
        page = paginator.get_page(paginator.num_pages)

    # Set number of adjacent pages to the current page
    page_offset = 2

    # Set start page in the page range that we are working with
    start_page = max(page.number - page_offset, 1)
    if start_page <= 3:
        start_page = 1

    # Set end page in the page range that we are working with
    end_page = page.number + page_offset + 1
    if end_page >= paginator.num_pages - 1:
        end_page = paginator.num_pages + 1

    # Assign the page range to the page object
    page.page_range = [n for n in range(start_page, end_page) if 0 < n <= paginator.num_pages]
    # Show first page only if it is out of current range
    page.show_first = 1 not in page.page_range
    # Show last page only if it is out of current range
    page.show_last = paginator.num_pages not in page.page_range

    return page
