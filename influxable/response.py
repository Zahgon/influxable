class InfluxDBResponse:
    def __init__(self, raw_json):
        self._raw_json = raw_json

    @property
    def raw(self):
        pass

    @property
    def main_serie(self):
        pass

    @property
    def series(self):
        pass

    @property
    def error(self):
        pass

    def raise_if_error(self):
        if self.error:
            from .exceptions import InfluxDBError
            raise InfluxDBError(self.error)


class InfluxDBSerieResponse:
    def __init__(self, json_serie):
        self._raw_json_serie = json_serie

    @property
    def raw(self):
        pass

    @property
    def columns(self):
        pass

    @property
    def name(self):
        pass

    @property
    def values(self):
        pass


class InfluxDBErrorResponse:
    def __init__(self, raw_json):
        self._raw_json = raw_json

    @property
    def raw(self):
        pass

    @property
    def error(self):
        pass
