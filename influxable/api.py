class InfluxDBApi:
    @staticmethod
    def get_debug_requests(request, seconds=10):
        pass

    @staticmethod
    def get_debug_vars(request):
        pass

    @staticmethod
    def ping(request, verbose=False):
        pass

    @staticmethod
    def execute_query(
        request,
        query,
        method='get',
        chunked=False,
        epoch='ns',
        pretty=False,
    ):
        pass

    @staticmethod
    def write_points(
        request,
        points,
        precision='ns',
        consistency='all',
        retention_policy_name='DEFAULT',
    ):
        pass
