import arrow
from datetime import datetime
from decimal import Decimal as D, InvalidOperation
from .helpers.utils import inv
from .exceptions import InfluxDBAttributeValueError


class TimestampPrecision:
    HOURS = 'h'
    MICROSECONDS = 'u'
    MILLISECONDS = 'ms'
    MINUTES = 'm'
    NANOSECONDS = 'ns'
    SECONDS = 's'


TIMESTAMP_CONVERT_RATIO = {
    TimestampPrecision.HOURS: inv(60 * 60),
    TimestampPrecision.MICROSECONDS: 1 * 1000 * 1000,
    TimestampPrecision.MILLISECONDS: 1000,
    TimestampPrecision.MINUTES: inv(60),
    TimestampPrecision.NANOSECONDS: 1 * 1000 * 1000 * 1000,
    TimestampPrecision.SECONDS: 1,
}


class BaseAttribute:
    def __init__(self, **kwargs):
        self._value = None
        self.raw_value = None
        self.attribute_name = kwargs.get('name', None)
        self.default = kwargs.get('default', None)
        self.enforce_cast = kwargs.get('enforce_cast', True)
        self.is_nullable = kwargs.get('is_nullable', True)
        self.validate_options()

    def clean(self, value):
        pass

    def clone(self):
        pass

    def get_internal_value(self):
        pass

    def get_prep_value(self):
        pass

    @property
    def name(self):
        pass

    def to_influx(self, value):
        pass

    def to_python(self, value):
        pass

    def reset(self):
        pass

    def set_internal_value(self, value):
        pass

    def validate(self, value):
        pass

    def validate_options(self):
        pass

    @property
    def value(self):
        pass


class GenericFieldAttribute(BaseAttribute):
    pass


class IntegerFieldAttribute(GenericFieldAttribute):
    def __init__(self, **kwargs):
        self.min_value = kwargs.get('min_value', None)
        self.max_value = kwargs.get('max_value', None)
        super(IntegerFieldAttribute, self).__init__(**kwargs)

    def to_influx(self, value):
        pass

    def to_python(self, value):
        pass

    def validate(self, value):
        pass

    def validate_options(self):
        pass


class FloatFieldAttribute(IntegerFieldAttribute):
    def __init__(self, **kwargs):
        self.max_nb_decimals = kwargs.get('max_nb_decimals', None)
        super(FloatFieldAttribute, self).__init__(**kwargs)

    def clean(self, value):
        pass

    def to_influx(self, value):
        pass

    def to_python(self, value):
        pass

    def validate_options(self):
        pass


class StringFieldAttribute(GenericFieldAttribute):
    def __init__(self, **kwargs):
        self.choices = kwargs.get('choices', None)
        self.max_length = kwargs.get('max_length', None)
        super(StringFieldAttribute, self).__init__(**kwargs)

    def to_influx(self, value):
        pass

    def to_python(self, value):
        pass

    def validate(self, value):
        pass

    def validate_options(self):
        pass


class BooleanFieldAttribute(GenericFieldAttribute):
    def to_influx(self, value):
        pass

    def to_python(self, value):
        pass


class TagFieldAttribute(BaseAttribute):
    pass


class TimestampFieldAttribute(BaseAttribute):
    def __init__(self, **kwargs):
        self.auto_now = kwargs.get('auto_now', True)
        self.precision = kwargs.get('precision', 'ns')
        super(TimestampFieldAttribute, self).__init__(**kwargs)

    def clean(self, value):
        pass

    def convert_to_nanoseconds(self, timestamp):
        pass

    def convert_to_precision(self, timestamp, precision):
        pass

    def to_influx(self, value):
        pass

    def to_python(self, value):
        pass

    def validate_options(self):
        pass


class DateTimeFieldAttribute(TimestampFieldAttribute):
    def __init__(self, **kwargs):
        self.str_format = kwargs.get('str_format', 'YYYY-MM-DD HH:mm:ss')
        super(DateTimeFieldAttribute, self).__init__(**kwargs)

    def clean(self, value):
        pass

    def get_internal_value(self):
        pass

    def to_influx(self, value):
        pass

    def to_python(self, value):
        pass
