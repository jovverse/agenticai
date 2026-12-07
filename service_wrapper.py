import json
import os
from typing import Any, Dict, List, Tuple
from semantic_kernel import Kernel
from semantic_kernel.functions import KernelArguments
from plugins.student_analytics_plugin import StudentAnalyticsPlugin


class SemanticKernelWorkflowService:
    """
    Service wrapper managing Semantic Kernel initialization, plugin registration,
    individual function execution, and sequential function chaining.
    """

    def __init__(self, output_dir: str = "outputs") -> None:
        self.kernel = Kernel()
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        self._register_plugins()

    def _register_plugins(self) -> None:
        """Registers native Python plugin classes into the Semantic Kernel instance."""
        self.kernel.add_plugin(
            StudentAnalyticsPlugin(),
            plugin_name="StudentAnalytics"
        )

    async def invoke_single_function(
        self,
        plugin_name: str,
        function_name: str,
        arguments: Dict[str, Any]
    ) -> str:
        """Executes an individual registered Semantic Kernel function."""
        try:
            kernel_args = KernelArguments(**arguments)
            result = await self.kernel.invoke(
                plugin_name=plugin_name,
                function_name=function_name,
                arguments=kernel_args
            )
            return str(result)
        except Exception as exc:
            raise RuntimeError(
                f"Execution failed in [{plugin_name}.{function_name}]: {exc}"
            ) from exc

    async def run_function_chain(
        self,
        chain_steps: List[Tuple[str, str, str]],
        initial_input_key: str,
        initial_input_value: Any,
        save_intermediates: bool = True
    ) -> Dict[str, Any]:
        """
        Executes a sequential pipeline of Semantic Kernel functions where the output
        of step N becomes the input argument of step N+1.
        """
        current_arg_name = initial_input_key
        current_value = initial_input_value
        execution_trace = []

        for step_idx, (plugin_name, function_name, next_arg_name) in enumerate(chain_steps, start=1):
            print(f"[Chain Step {step_idx}/{len(chain_steps)}] Invoking {plugin_name}.{function_name}...")

            step_output = await self.invoke_single_function(
                plugin_name=plugin_name,
                function_name=function_name,
                arguments={current_arg_name: current_value}
            )

            if save_intermediates:
                artifact_path = os.path.join(
                    self.output_dir,
                    f"step_{step_idx}_{function_name}.json"
                )
                with open(artifact_path, "w", encoding="utf-8") as f:
                    f.write(step_output)

            execution_trace.append({
                "step": step_idx,
                "function": f"{plugin_name}.{function_name}",
                "output_preview": step_output[:200] + "..." if len(step_output) > 200 else step_output
            })

            current_value = step_output
            current_arg_name = next_arg_name

        final_report_path = os.path.join(self.output_dir, "final_performance_report.json")
        with open(final_report_path, "w", encoding="utf-8") as f:
            f.write(current_value)

        return {
            "trace": execution_trace,
            "final_output": json.loads(current_value),
            "report_path": final_report_path
        }
