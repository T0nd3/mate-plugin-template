from mate_bench.plugin import EnginePlugin, PluginManifest
from mate_bench.schema import ModelInfo, GenerateResult


class YourEngine:
    name = "yourname"
    manifest = PluginManifest(requires_mate_bench=">=0.1,<0.2", api_version=1)

    # List the runtime names your backend supports.
    # Common values: "cuda", "rocm", "metal", "cpu"
    supported_runtimes: list[str] = ["cuda", "rocm", "cpu"]

    def is_available(self) -> bool:
        """Return True if the backend is reachable (e.g. server running, SDK installed)."""
        raise NotImplementedError

    def version(self) -> str:
        """Return the backend version string, e.g. "1.2.3"."""
        raise NotImplementedError

    def list_models(self) -> list[dict]:
        """Return a list of available models, each a dict with at least {"name": str}."""
        raise NotImplementedError

    def model_info(self, name: str) -> ModelInfo:
        """Return metadata for a model by name."""
        raise NotImplementedError

    def generate(self, model: str, prompt: str, options: dict | None = None) -> GenerateResult:
        """
        Run a single generation and return the result.

        The returned object must have:
          - generated_tokens: int
          - eval_duration_ns: int   (nanoseconds)
          - tokens_per_second: float
        """
        raise NotImplementedError

    def pull(self, model: str, on_progress=None) -> None:
        """
        Download or prepare a model.
        Call on_progress({"status": str, "completed": int, "total": int}) during download
        if the callback is provided.
        """
        raise NotImplementedError
