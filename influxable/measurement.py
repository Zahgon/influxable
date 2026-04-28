import os
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from .attributes import BaseAttribute, GenericFieldAttribute, \
    TagFieldAttribute, TimestampFieldAttribute
from .db.query import Query, BulkInsertQuery
from .response import InfluxDBResponse
from .serializers import MeasurementPointSerializer
from .exceptions import InfluxDBAttributeValueError

EXTENDED_ATTRIBUTE_PREFIX_NAME = '__attribute__'

TEMPLATE_FILE_NAME = 'simple_measurement.py.jinja'


class MeasurementMeta(type):
    def __init__(cls, name, *args, **kwargs):
        super(MeasurementMeta, cls).__init__(name, *args, **kwargs)
        attribute_names = cls._get_attribute_names()
        cls._extend_attributes(attribute_names)

        get_query = cls._factory_get_query()
        setattr(cls, 'get_query', get_query)

    def __call__(cls, *args, **kwargs):
        setattr(cls, '_get_attributes', cls._get_attributes)
        instance = type.__call__(cls, *args, **kwargs)
        return instance

    def _factory_get_query(cls):
        pass

    def _get_attribute_names(cls):
        pass

    def _get_attributes(cls):
        pass

    def _get_timestamp_attributes(cls):
        pass

    def _extend_attributes(cls, attribute_names):
        pass


class Measurement(object, metaclass=MeasurementMeta):
    parser_class = MeasurementPointSerializer
    measurement_name = 'default'

    def __init__(self, **kwargs):
        self.check_attribute_values(**kwargs)
        self.clone_attributes()
        self.fill_values(**kwargs)

    def check_attribute_values(self, **kwargs):
        pass

    def clone_attributes(self):
        pass

    def dict(self):
        pass

    def get_attributes(self):
        pass

    def get_attribute_names(self):
        pass

    def get_ext_attribute_names(self):
        pass

    def get_timestamp_attributes(self):
        pass

    def get_prep_value(self):
        pass

    def fill_values(self, **kwargs):
        pass

    def items(self):
        pass

    @staticmethod
    def bulk_save(points):
        pass


def SimpleMeasurement(measurement_name, field_names, tag_names=[]):
    pass
