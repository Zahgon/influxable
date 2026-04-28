import os
import humps
from pathlib import Path
from influxable import Influxable, attributes
from influxable.db import InfluxDBAdmin
from jinja2 import Environment, FileSystemLoader

client = Influxable()

TEMPLATE_FILE_NAME = 'auto_generated_measurement.py.jinja'


def get_classname(cls):
    return cls.__name__


def pascalize(str):
    pass


FIELD_TYPE_ATTRIBUTE_MAP = {
    'integer': get_classname(attributes.IntegerFieldAttribute),
    'float': get_classname(attributes.FloatFieldAttribute),
    'boolean': get_classname(attributes.BooleanFieldAttribute),
    'string': get_classname(attributes.StringFieldAttribute),
}

TAG_CLASSNAME = get_classname(attributes.TagFieldAttribute)


class AutoGenerateMeasurement():
    @staticmethod
    def get_template_path():
        pass

    @staticmethod
    def retrieve_measurement_fields():
        pass

    @staticmethod
    def run(*args, **kwargs):
        pass
