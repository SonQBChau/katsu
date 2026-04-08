from unittest import TestCase
from unittest.mock import MagicMock
from chord_metadata_service.mohpackets.pagination import (
    CustomPagination,
    CustomRouterPaginated,
    DEFAULT_PAGE,
    DEFAULT_PAGE_SIZE,
)

class MockQuerySet:
    def __init__(self, count):
        self._count = count
        self.items = list(range(count))

    def count(self):
        return self._count

    def __getitem__(self, key):
        return self.items[key]


class TestCustomPagination(TestCase):
    def setUp(self):
        self.pagination = CustomPagination()
        self.queryset = MockQuerySet(250)

    def test_paginate_queryset_default(self):
        input_data = CustomPagination.Input()
        result = self.pagination.paginate_queryset(self.queryset, input_data)

        self.assertEqual(len(result["items"]), DEFAULT_PAGE_SIZE)
        self.assertEqual(result["count"], DEFAULT_PAGE_SIZE)
        self.assertEqual(result["next_page"], 2)
        self.assertIsNone(result["previous_page"])

    def test_paginate_queryset_first_page(self):
        input_data = CustomPagination.Input(page=1, page_size=50)
        result = self.pagination.paginate_queryset(self.queryset, input_data)

        self.assertEqual(len(result["items"]), 50)
        self.assertEqual(result["count"], 50)
        self.assertEqual(result["items"][0], 0)
        self.assertEqual(result["items"][-1], 49)
        self.assertEqual(result["next_page"], 2)
        self.assertIsNone(result["previous_page"])

    def test_paginate_queryset_middle_page(self):
        input_data = CustomPagination.Input(page=3, page_size=50)
        result = self.pagination.paginate_queryset(self.queryset, input_data)

        self.assertEqual(len(result["items"]), 50)
        self.assertEqual(result["count"], 50)
        self.assertEqual(result["items"][0], 100)
        self.assertEqual(result["items"][-1], 149)
        self.assertEqual(result["next_page"], 4)
        self.assertEqual(result["previous_page"], 2)

    def test_paginate_queryset_last_page(self):
        input_data = CustomPagination.Input(page=5, page_size=50)
        result = self.pagination.paginate_queryset(self.queryset, input_data)

        self.assertEqual(len(result["items"]), 50)
        self.assertEqual(result["count"], 50)
        self.assertEqual(result["items"][0], 200)
        self.assertEqual(result["items"][-1], 249)
        self.assertIsNone(result["next_page"])
        self.assertEqual(result["previous_page"], 4)

    def test_paginate_queryset_partial_last_page(self):
        input_data = CustomPagination.Input(page=3, page_size=100)
        result = self.pagination.paginate_queryset(self.queryset, input_data)

        self.assertEqual(len(result["items"]), 50)
        self.assertEqual(result["count"], 50)
        self.assertEqual(result["items"][0], 200)
        self.assertEqual(result["items"][-1], 249)
        self.assertIsNone(result["next_page"])
        self.assertEqual(result["previous_page"], 2)

    def test_paginate_queryset_out_of_bounds(self):
        input_data = CustomPagination.Input(page=4, page_size=100)
        result = self.pagination.paginate_queryset(self.queryset, input_data)

        self.assertEqual(len(result["items"]), 0)
        self.assertEqual(result["count"], 0)
        self.assertIsNone(result["next_page"])
        self.assertEqual(result["previous_page"], 3)


class TestCustomRouterPaginated(TestCase):
    def test_custom_router_paginated_initialization(self):
        router = CustomRouterPaginated()
        self.assertEqual(router.pagination_class, CustomPagination)
