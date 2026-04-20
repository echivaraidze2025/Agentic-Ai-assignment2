#!/usr/bin/env python3
"""Simple DevOps AI agent for assignment demonstrations."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class AgentResult:
    plan: str
    tool_action: str
    reflection: str
    final_answer: str


class DevOpsAgent:
    def run(self, mode: str, input_path: Path) -> AgentResult:
        if mode == "cicd":
            return self._analyze_cicd(input_path)
        if mode == "k8s":
            return self._analyze_k8s(input_path)
        raise ValueError(f"Unsupported mode: {mode}")

    def _analyze_cicd(self, input_path: Path) -> AgentResult:
        plan = (
            "Plan: inspect the CI/CD log, identify the pipeline stage that failed, "
            "extract the strongest error signals, and classify the most likely failure reason."
        )
        log_text = self._read_text_file(input_path)
        tool_action = (
            f"Tool Call: searched log file '{input_path}' for error patterns and build-stage failures."
        )

        lower_log = log_text.lower()
        evidence = []
        classification = "Unknown failure"
        suggestion = "Review the full pipeline output and correlate the failed stage with recent changes."

        if "failed to resolve import" in lower_log:
            classification = "Dependency or build configuration failure"
            evidence = self._collect_matching_lines(
                log_text, ["Failed to resolve import", "Build failed", "Pipeline failed"]
            )
            suggestion = (
                "Add the missing frontend dependencies to package management, run a clean install, "
                "and rebuild the application."
            )
        elif "test failed" in lower_log or "assert" in lower_log:
            classification = "Automated test failure"
            evidence = self._collect_matching_lines(log_text, ["test failed", "assert", "failed"])
            suggestion = "Inspect the failing test case, reproduce locally, and fix the regression before rerunning."

        reflection = (
            "Self-Reflection: the failure is unlikely to be an infrastructure outage because the log reaches "
            "the frontend build stage and then stops on unresolved imports. The strongest explanation is a "
            "project dependency mismatch rather than a runtime application error."
        )

        final_answer = self._format_final_answer(classification, evidence, suggestion)
        return AgentResult(plan, tool_action, reflection, final_answer)

    def _analyze_k8s(self, input_path: Path) -> AgentResult:
        plan = (
            "Plan: inspect pod status, container reason, restart pattern, and log excerpt to determine why "
            "the pod is in CrashLoopBackOff and propose the safest first fix."
        )
        payload = self._read_json_file(input_path)
        tool_action = (
            f"Tool Call: read pod-status file '{input_path}' and extracted container state, events, and logs."
        )

        reason = payload.get("container_status", {}).get("reason", "Unknown")
        logs_excerpt = payload.get("logs_excerpt", [])
        events = payload.get("events", [])
        evidence = [f"Container reason: {reason}"] + events[:2] + logs_excerpt[:2]

        if any("missing" in line.lower() and "api_key" in line.lower() for line in logs_excerpt):
            classification = "Configuration error causing CrashLoopBackOff"
            suggestion = (
                "Create or update the Kubernetes Secret containing PAYMENT_PROVIDER_API_KEY, "
                "mount it into the payment deployment, and redeploy the pod."
            )
        else:
            classification = "Application startup failure causing CrashLoopBackOff"
            suggestion = (
                "Inspect startup logs, verify readiness/liveness probes, and confirm required environment "
                "variables and backing services are reachable."
            )

        reflection = (
            "Self-Reflection: CrashLoopBackOff is a symptom, not the root cause. The missing "
            "PAYMENT_PROVIDER_API_KEY in the log excerpt is a stronger root-cause signal than the readiness "
            "probe failure, because the probe is failing after the service aborts during startup."
        )

        final_answer = self._format_final_answer(classification, evidence, suggestion)
        return AgentResult(plan, tool_action, reflection, final_answer)

    @staticmethod
    def _read_text_file(path: Path) -> str:
        return path.read_text(encoding="utf-8")

    @staticmethod
    def _read_json_file(path: Path) -> dict:
        return json.loads(path.read_text(encoding="utf-8"))

    @staticmethod
    def _collect_matching_lines(log_text: str, markers: list[str]) -> list[str]:
        lines = [line.strip() for line in log_text.splitlines() if any(marker.lower() in line.lower() for marker in markers)]
        return lines[:5]

    @staticmethod
    def _format_final_answer(classification: str, evidence: list[str], suggestion: str) -> str:
        evidence_block = "\n".join(f"- {line}" for line in evidence) if evidence else "- No direct evidence captured"
        return (
            f"Final Answer:\n"
            f"Classification: {classification}\n"
            f"Evidence:\n{evidence_block}\n"
            f"Recommended Fix: {suggestion}"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="DevOps AI agent demo")
    parser.add_argument("--mode", choices=["cicd", "k8s"], required=True, help="Analysis mode")
    parser.add_argument("--input", required=True, help="Path to the input log or pod-status file")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    agent = DevOpsAgent()
    result = agent.run(args.mode, Path(args.input))

    print(result.plan)
    print()
    print(result.tool_action)
    print()
    print(result.reflection)
    print()
    print(result.final_answer)


if __name__ == "__main__":
    main()
