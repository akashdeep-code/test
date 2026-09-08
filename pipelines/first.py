from prophecy_pipeline_sdk.graph import *
from prophecy_pipeline_sdk.properties import *
args = PipelineArgs(label = "first", version = 1, auto_layout = False)

with Pipeline(args) as pipeline:
    first__single_value_query = Process(
        name = "first__single_value_query",
        properties = ModelTransform(modelName = "first__single_value_query"),
        input_ports = None
    )

