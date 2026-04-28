from .. import Influxable, exceptions, serializers
from .criteria import Criteria
from .query import RawQuery
from ..response import InfluxDBResponse


class Privileges:
    ALL = 'ALL'
    READ = 'READ'
    WRITE = 'WRITE'


PRIVILEGE_VALUES = ['ALL', 'READ', 'WRITE']


class GenericDBAdminCommand:
    @staticmethod
    def _add_database_name_to_options(options):
        pass

    @staticmethod
    def _execute_query(query, options={}):
        pass

    @staticmethod
    def _execute_query_with_parser(
        query,
        parser=serializers.FlatFormattedSerieSerializer,
        options={},
    ):
        pass

    @staticmethod
    def _get_formatted_privilege(privilege):
        pass

    @staticmethod
    def _get_formatted_user_name(user_name):
        pass

    @staticmethod
    def _generate_from_clause(measurements):
        pass

    @staticmethod
    def _generate_where_clause(criteria):
        pass

    @staticmethod
    def _generate_limit_clause(limit):
        pass

    @staticmethod
    def _generate_offset_clause(offset):
        pass

    @staticmethod
    def _generate_default_clause(is_default=False):
        pass

    @staticmethod
    def _generate_duration_clause(duration=None):
        pass

    @staticmethod
    def _generate_replication_clause(replication=None):
        pass

    @staticmethod
    def _generate_shard_duration_clause(sh_duration=None):
        pass

    @staticmethod
    def _get_database_name():
        pass

    @staticmethod
    def _get_full_database_name():
        pass

    @staticmethod
    def _get_influxable_instance():
        pass

    @staticmethod
    def _format_with_simple_quote(string):
        pass

    @staticmethod
    def _format_with_double_quote(string):
        pass


class AlterAdminCommand:
    @staticmethod
    def alter_retention_policy(
        policy_name,
        duration=None,
        replication=None,
        shard_duration=None,
        is_default=False,
    ):
        pass


class CreateAdminCommand:
    @staticmethod
    def create_continuous_query():
        raise NotImplementedError

    @staticmethod
    def create_database(
        new_database_name,
        duration=None,
        replication=None,
        shard_duration=None,
        policy_name=None,
    ):
        pass

    @staticmethod
    def create_retention_policy(
        policy_name,
        duration=None,
        replication=None,
        shard_duration=None,
        is_default=False,
    ):
        pass

    @staticmethod
    def create_subscription(subscription_name, hosts, any=False):
        pass

    @staticmethod
    def create_user(user_name, password, with_privileges=False):
        pass


class DeleteAdminCommand:
    @staticmethod
    def delete(measurements=[], criteria=[]):
        pass


class DropAdminCommand:
    @staticmethod
    def drop_continuous_query(query_name):
        pass

    @staticmethod
    def drop_database(database_name_to_delete):
        pass

    @staticmethod
    def drop_measurement(measurement_name):
        pass

    @staticmethod
    def drop_retention_policy(policy_name):
        pass

    @staticmethod
    def drop_series(measurements=[], criteria=[]):
        pass

    @staticmethod
    def drop_shard(shard_id):
        pass

    @staticmethod
    def drop_subscription(subscription_name):
        pass

    @staticmethod
    def drop_user(user_name):
        pass


class ExplainAdminCommand:
    @staticmethod
    def explain(query, analyze=False):
        pass


class GrantAdminCommand:
    @staticmethod
    def grant(privilege, user_name):
        pass


class KillAdminCommand:
    @staticmethod
    def kill(query_id):
        pass


class RevokeAdminCommand:
    @staticmethod
    def revoke(privilege, user_name):
        pass


class ShowAdminCommand:
    @staticmethod
    def show_field_key_cardinality(exact=False):
        pass

    @staticmethod
    def show_measurement_cardinality(exact=False):
        pass

    @staticmethod
    def show_series_cardinality(exact=False):
        pass

    @staticmethod
    def show_tag_key_cardinality(exact=False):
        pass

    @staticmethod
    def show_tag_values_cardinality(key, exact=False):
        pass

    @staticmethod
    def show_continuous_queries():
        pass

    @staticmethod
    def show_diagnostics():
        pass

    @staticmethod
    def show_field_keys(measurements=[]):
        pass

    @staticmethod
    def show_grants(user_name):
        pass

    @staticmethod
    def show_databases():
        pass

    @staticmethod
    def show_measurements(criteria=[]):
        pass

    @staticmethod
    def show_queries():
        pass

    @staticmethod
    def show_retention_policies():
        pass

    @staticmethod
    def show_series(measurements=[], criteria=[], limit=None, offset=None):
        pass

    @staticmethod
    def show_stats():
        pass

    @staticmethod
    def show_shards():
        pass

    @staticmethod
    def show_shard_groups():
        pass

    @staticmethod
    def show_subscriptions():
        pass

    @staticmethod
    def show_tag_keys(measurements=[]):
        pass

    @staticmethod
    def show_tag_values(key, measurements=[]):
        pass

    @staticmethod
    def show_users():
        pass


class InfluxDBAdmin(
    GenericDBAdminCommand,
    AlterAdminCommand,
    CreateAdminCommand,
    DeleteAdminCommand,
    DropAdminCommand,
    ExplainAdminCommand,
    GrantAdminCommand,
    KillAdminCommand,
    RevokeAdminCommand,
    ShowAdminCommand,
):
    pass
