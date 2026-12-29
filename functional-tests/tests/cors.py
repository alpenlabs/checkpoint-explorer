import flexitest

from envs import testenv


@flexitest.register
class CorsPreflightTest(testenv.ExplorerTestBase):
    def __init__(self, ctx: flexitest.InitContext):
        ctx.set_env("explorer")

    def main(self, ctx: flexitest.RunContext):
        client = self.get_client(ctx)
        response = client.preflight_checkpoints("http://localhost:5173")

        assert 200 <= response.status_code < 300, response.status_code
        assert response.headers["Access-Control-Allow-Origin"] == "*"
        methods = response.headers["Access-Control-Allow-Methods"].split(",")
        assert {method.strip() for method in methods} == {"GET", "POST"}
        return True
