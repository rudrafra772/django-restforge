from django.core.paginator import Paginator, Page
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response


class Pagination(PageNumberPagination):
    page_size = 10  
    page_size_query_param = 'page_size'  
    max_page_size = 100

    def get_paginated_response(self, data):
        """Customize the paginated response format."""
        if not data:
            return Response(None)
        return Response({
            'count': self.page.paginator.count,
            'total_pages': self.page.paginator.num_pages,
            'current_page': self.page.number,
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'results': data
        })


def get_paginated_response(data, count:int=5, page:int=1) -> Page:
    """
    Function returns the paginated object for the data

    Args:
        data (list): The list of data to paginate.
        count (int, optional): The number of items per page. Defaults to 10.
        page (int, optional): The page number to return. Defaults to 1.
        
    Returns:
        Page: The paginated object for the requested page.

    """
    paginator = Paginator(data, count)
    page_obj = paginator.get_page(page)

    return page_obj