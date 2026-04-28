from .api import InfluxDBApi
from .connection import Connection
from .helpers.decorators import Singleton


@Singleton
class Influxable:
    def __init__(self, *args, **kwargs):
        self.connection = Connection(*args, **kwargs)

    def create_connection(self, *args, **kwargs):
        pass

    def ping(self, *args, **kwargs):
        pass

    def execute_query(self, *args, **kwargs):
        pass

    def write_points(self, *args, **kwargs):
        pass

    @property
    def base_url(self):
        pass

    @property
    def database_name(self):
        pass

    @property
    def full_database_name(self):
        pass

    @property
    def policy_name(self):
        pass
