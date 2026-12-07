import asyncio
import json
from service_wrapper import SemanticKernelWorkflowService


async def main() -> None:
    service = SemanticKernelWorkflowService(output_dir="outputs")
    dataset_path = "data/student_marks.csv"

    print("=" * 65)
    print("PART 1: INDIVIDUAL FUNCTION EXECUTION TEST")
    print("=" * 65)
    cleaned_json = await service.invoke_single_function(
        plugin_name="StudentAnalytics",
        function_name="validate_and_clean_data",
        arguments={"file_path": dataset_path}
    )
    cleaned_preview = json.loads(cleaned_json)
    print(f"Cleaned Records Count: {cleaned_preview['clean_records']}")
    print(f"Audit Log: {cleaned_preview['audit_notes']}\n")

    print("=" * 65)
    print("PART 2: FULL SEQUENTIAL FUNCTION CHAIN EXECUTION")
    print("=" * 65)
    pipeline = [
        ("StudentAnalytics", "validate_and_clean_data", "cleaned_data_json"),
        ("StudentAnalytics", "calculate_metrics_and_grades", "enriched_data_json"),
        ("StudentAnalytics", "generate_performance_summary", "final_output")
    ]

    result = await service.run_function_chain(
        chain_steps=pipeline,
        initial_input_key="file_path",
        initial_input_value=dataset_path,
        save_intermediates=True
    )

    final_report = result["final_output"]
    print("\n--- FINAL COHORT SUMMARY ---")
    print(json.dumps(final_report["cohort_overview"], indent=2))
    print("\n--- CATEGORY DISTRIBUTION ---")
    print(json.dumps(final_report["category_distribution"], indent=2))
    print(f"\nTop Performer: {final_report['top_performer']}")
    print(f"At-Risk Students Requiring Intervention: {len(final_report['at_risk_intervention_list'])}")
    print(f"Full report saved to: {result['report_path']}\n")

    print("=" * 65)
    print("PART 3: ERROR HANDLING & VALIDATION TEST")
    print("=" * 65)
    try:
        await service.invoke_single_function(
            plugin_name="StudentAnalytics",
            function_name="validate_and_clean_data",
            arguments={"file_path": "data/non_existent_file.csv"}
        )
    except RuntimeError as err:
        print(f"Caught expected error cleanly: {err}")


if __name__ == "__main__":
    asyncio.run(main())
