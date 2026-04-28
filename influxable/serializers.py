import json
import itertools
import pandas as pd
from .exceptions import InfluxDBInvalidResponseError
from .response import InfluxDBResponse


class BaseSerializer:
    def __init__(self, response, *args, **kwargs):
        if not isinstance(response, InfluxDBResponse):
            msg = '\'response\' must be type of InfluxDBResponse'
            raise InfluxDBInvalidResponseError(msg)
        self.response = response

    def convert(self):
        pass


class JsonSerializer(BaseSerializer):
    def convert(self):
        pass


class FormattedSerieSerializer(BaseSerializer):
    def convert(self):
        pass


class FlatFormattedSerieSerializer(FormattedSerieSerializer):
    def convert(self):
        pass


class FlatSimpleResultSerializer(BaseSerializer):
    def convert(self):
        pass


class FlatSingleValueSerializer(FlatSimpleResultSerializer):
    def convert(self):
        pass


class PandasSerializer(BaseSerializer):
    def convert(self):
        pass


class MeasurementPointSerializer(FlatFormattedSerieSerializer):
    def __init__(self, response, measurement):
        from .measurement import MeasurementMeta
        if not isinstance(response, InfluxDBResponse):
            msg = '\'response\' must be type of InfluxDBResponse'
            raise InfluxDBInvalidResponseError(msg)
        if not isinstance(measurement, MeasurementMeta):
            msg = '\'measurement\' must be type of Measurement'
            raise InfluxDBInvalidResponseError(msg)
        self.response = response
        self.measurement = measurement

    def convert(self):
        pass

    def convert_to_seconds(self, attr_names, series):
        pass
