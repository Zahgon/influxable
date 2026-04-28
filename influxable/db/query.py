from functools import lru_cache
from .criteria import Criteria
from .function import aggregations
from ..response import InfluxDBResponse
from ..serializers import BaseSerializer
from .. import Influxable, exceptions


class RawQuery:
    def __init__(self, str_query=''):
        self.str_query = str_query

    def execute(self):
        return self.raw_response

    @property
    def query(self):
        pass

    @property
    def raw_response(self):
        pass

    @lru_cache(maxsize=None)
    def _resolve(self, *args, **kwargs):
        pass


class SelectQueryClause:
    def __init__(self):
        super(SelectQueryClause, self).__init__()
        self.select_clause = 'SELECT {fields}'
        self.selected_fields = []
        self.default_selected_fields = '*'

    def validate_field(self, field):
        pass

    def select(self, *fields):
        pass

    def _prepare_select_clause(self):
        if len(self.selected_fields):
            joined_fields = ','.join(self.selected_fields)
        else:
            joined_fields = self.default_selected_fields
        return self.select_clause.format(fields=joined_fields)


class IntoQueryClause:
    def __init__(self):
        super(IntoQueryClause, self).__init__()
        self.into_clause = 'INTO {measurement}'
        self.selected_into_measurement = None

    def validate_measurement(self, measurement):
        pass

    def into(self, measurement):
        pass

    def _prepare_into_clause(self):
        into_clause = ''
        if self.selected_into_measurement is not None:
            into_clause = self.into_clause.format(
                measurement=self.selected_into_measurement,
            )
        return into_clause


class FromQueryClause:
    def __init__(self):
        super(FromQueryClause, self).__init__()
        self.from_clause = 'FROM {measurements}'
        self.selected_measurements = 'default'

    def validate_measurements(self, measurements):
        pass

    def from_measurements(self, *measurements):
        pass

    def _prepare_from_clause(self):
        return self.from_clause.format(measurements=self.selected_measurements)


class WhereQueryClause:
    def __init__(self):
        super(WhereQueryClause, self).__init__()
        self.where_clause = 'WHERE {criteria}'
        self.selected_criteria = []

    def validate_criteria(self, criteria):
        pass

    def where(self, *criteria):
        pass

    def _prepare_where_clause(self):
        where_clause = ''
        if len(self.selected_criteria):
            criteria = [c.evaluate() for c in self.selected_criteria]
            eval_criteria = ' AND '.join(criteria)
            where_clause = self.where_clause.format(criteria=eval_criteria)
        return where_clause


class LimitQueryClause:
    def __init__(self):
        super(LimitQueryClause, self).__init__()
        self.limit_value = None

    def validate_value(self, value):
        pass

    def limit(self, value):
        pass

    def _prepare_limit_clause(self):
        limit_clause = ''
        if self.limit_value is not None:
            limit_clause = 'LIMIT {}'.format(self.limit_value)
        return limit_clause


class SLimitQueryClause:
    def __init__(self):
        super(SLimitQueryClause, self).__init__()
        self.slimit_value = None

    def validate_value(self, value):
        pass

    def slimit(self, value):
        pass

    def _prepare_slimit_clause(self):
        slimit_clause = ''
        if self.slimit_value is not None:
            slimit_clause = 'SLIMIT {}'.format(self.slimit_value)
        return slimit_clause


class OffsetQueryClause:
    def __init__(self):
        super(OffsetQueryClause, self).__init__()
        self.offset_value = None

    def validate_value(self, value):
        pass

    def offset(self, value):
        pass

    def _prepare_offset_clause(self):
        offset_clause = ''
        if self.offset_value is not None:
            offset_clause = 'OFFSET {}'.format(self.offset_value)
        return offset_clause


class SOffsetQueryClause:
    def __init__(self):
        super(SOffsetQueryClause, self).__init__()
        self.soffset_value = None

    def validate_value(self, value):
        pass

    def soffset(self, value):
        pass

    def _prepare_soffset_clause(self):
        soffset_clause = ''
        if self.soffset_value is not None:
            soffset_clause = 'SOFFSET {}'.format(self.soffset_value)
        return soffset_clause


class GroupByQueryClause:
    def __init__(self):
        super(GroupByQueryClause, self).__init__()
        self.group_by_clause = 'GROUP BY {}'
        self.time_subclause = 'time({params})'
        self.fill_subclause = 'fill({fill})'
        self.selected_group_by_tags = ['*']
        self.has_group_by_tags = False
        self.has_group_by_time = False
        self.interval_value = None
        self.shift_value = None
        self.fill_value = None

    def validate_tags(self, tags):
        pass

    def validate_fill(self, value):
        pass

    def validate_range_by(self, interval, shift, fill, tags):
        pass

    def group_by(self, *tags):
        pass

    def range_by(self, interval, shift=None, fill=None, tags=[]):
        pass

    def _prepare_time_subclause(self):
        if self.shift_value:
            params = ','.join([self.interval_value, self.shift_value])
        else:
            params = self.interval_value
        time_subclause = self.time_subclause.format(params=params)
        return time_subclause

    def _prepare_fill_subclause(self):
        fill_subclause = ''
        if self.fill_value:
            fill_subclause = self.fill_subclause.format(fill=self.fill_value)
        return fill_subclause

    def _prepare_group_by_tags_clause(self):
        tags = ', '.join(self.selected_group_by_tags)
        group_by_clause = self.group_by_clause.format(tags)
        return group_by_clause

    def _prepare_group_by_time_clause(self):
        tags = ','.join(self.selected_group_by_tags)
        time_subclause = self._prepare_time_subclause()
        fill_subclause = self._prepare_fill_subclause()
        temp_clause = time_subclause
        if tags:
            temp_clause += ','
            temp_clause += tags
        if fill_subclause:
            temp_clause += ' '
            temp_clause += fill_subclause
        group_by_clause = self.group_by_clause.format(temp_clause)
        return group_by_clause

    def _prepare_group_by_clause(self):
        group_by_clause = ''
        if self.has_group_by_tags:
            group_by_clause = self._prepare_group_by_tags_clause()
        if self.has_group_by_time:
            group_by_clause = self._prepare_group_by_time_clause()
        return group_by_clause


class OrderByQueryClause:
    def __init__(self):
        super(OrderByQueryClause, self).__init__()
        self.is_chronological_sort = None

    def asc(self):
        pass

    def desc(self):
        pass

    def _prepare_order_by_clause(self):
        order_by_clause = ''
        if self.is_chronological_sort is not None:
            order_by_value = 'ASC' if self.is_chronological_sort else 'DESC'
            order_by_clause = 'ORDER BY {}'.format(order_by_value)
        return order_by_clause


class TimezoneClause:
    def __init__(self):
        super(TimezoneClause, self).__init__()
        self.timezone_clause = 'tz(\'{timezone}\')'
        self.timezone_value = None

    def validate_timezone(self, value):
        pass

    def tz(self, value):
        pass

    def _prepare_timezone_clause(self):
        timezone_value = ''
        if self.timezone_value is not None:
            timezone_value = self.timezone_clause.format(
                timezone=self.timezone_value,
            )
        return timezone_value


class SelectAggregation:
    def count(self, value='*'):
        pass

    def distinct(self, value='*'):
        pass

    def integral(self, value='*'):
        pass

    def mean(self, value='*'):
        pass

    def median(self, value='*'):
        pass

    def mode(self, value='*'):
        pass

    def spread(self, value='*'):
        pass

    def std_dev(self, value='*'):
        pass

    def sum(self, value='*'):
        pass


class GenericQuery(
    SelectQueryClause,
    IntoQueryClause,
    FromQueryClause,
    WhereQueryClause,
    LimitQueryClause,
    SLimitQueryClause,
    OffsetQueryClause,
    SOffsetQueryClause,
    GroupByQueryClause,
    OrderByQueryClause,
    TimezoneClause,
    SelectAggregation,
):
    def __init__(self):
        super(GenericQuery, self).__init__()


class Query(GenericQuery, RawQuery):
    def __init__(self):
        super(Query, self).__init__()

    def _get_initial_query(self):
        initial_query = ' '.join([
            '{select_clause}',
            '{into_clause}',
            '{from_clause}',
            '{where_clause}',
            '{limit_clause}',
            '{offset_clause}',
            '{slimit_clause}',
            '{soffset_clause}',
            '{group_by_clause}',
            '{order_by_clause}',
            '{timezone_clause}',
        ])
        return initial_query

    def _get_prepared_query(self):
        initial_query = self._get_initial_query()
        select_clause = self._prepare_select_clause()
        into_clause = self._prepare_into_clause()
        from_clause = self._prepare_from_clause()
        where_clause = self._prepare_where_clause()
        limit_clause = self._prepare_limit_clause()
        offset_clause = self._prepare_offset_clause()
        slimit_clause = self._prepare_slimit_clause()
        soffset_clause = self._prepare_soffset_clause()
        group_by_clause = self._prepare_group_by_clause()
        order_by_clause = self._prepare_order_by_clause()
        timezone_clause = self._prepare_timezone_clause()
        prepared_query = initial_query.format(
            select_clause=select_clause,
            into_clause=into_clause,
            from_clause=from_clause,
            where_clause=where_clause,
            limit_clause=limit_clause,
            offset_clause=offset_clause,
            slimit_clause=slimit_clause,
            soffset_clause=soffset_clause,
            group_by_clause=group_by_clause,
            order_by_clause=order_by_clause,
            timezone_clause=timezone_clause,
        )
        prepared_query = ' '.join(prepared_query.split())
        prepared_query = prepared_query.strip()
        return prepared_query

    def execute(self):
        prepared_query = self._get_prepared_query()
        # print('prepared_query', prepared_query)
        self.str_query = prepared_query
        return super().execute()

    def format(self, result, parser_class=BaseSerializer, **kwargs):
        pass

    def evaluate(self, parser_class=BaseSerializer, **kwargs):
        result = InfluxDBResponse(self.execute())
        result.raise_if_error()
        formatted_result = self.format(result, parser_class, **kwargs)
        return formatted_result


class BulkInsertQuery(RawQuery):
    @lru_cache(maxsize=None)
    def _resolve(self, *args, **kwargs):
        pass
