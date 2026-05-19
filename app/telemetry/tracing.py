from opentelemetry import trace

from opentelemetry.sdk.trace import TracerProvider

from opentelemetry.sdk.trace.export import (
    BatchSpanProcessor
)

from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import (
    OTLPSpanExporter
)

from opentelemetry.sdk.resources import Resource


resource = Resource.create({
    "service.name": "expense-ai-service"
})

provider = TracerProvider(
    resource=resource
)

otlp_exporter = OTLPSpanExporter(
    endpoint="http://localhost:4317",
    insecure=True
)

processor = BatchSpanProcessor(
    otlp_exporter
)

provider.add_span_processor(
    processor
)

trace.set_tracer_provider(
    provider
)

tracer = trace.get_tracer(__name__)