"""Read-only 9.22.0 fixture qualification. Only coverage.json is public."""
import collections
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import hostlab

ROOT = Path(os.environ["ART_WORK"])
SUMMARY = ROOT / "coverage.json"
REVISION = "28b0c2373f91685cc88211837f0ce23471bc7426"
SAMPLES = {
    9160200: "a80c4e0189458c9d58590121710f7e8a224f841b262709299f4d331f613407fa",
    9180300: "4b47fbf0db6d2ae662181540861f4c2e2a2aa4861b1853f2ddd52a47ba68c5a8",
    9220200: "e895528ffa8269e645ccdb1eff98b54b203062786d7723e70a46adccbb67ae7b",
    9220300: "d3809542d1fd05dd801f48ff3202a6f9343d6556e46f631c6eca93a4a4be70e1",
}
VERSIONS = {9160200: "9.16.0", 9180300: "9.18.0", 9220200: "9.22.0", 9220300: "9.22.0"}
# Exact single-card FeedItemUi roles and their two callers were established independently in run 46923628059.
DOUBLE_FEED_SHA = {
    9220200: "df33567fa24753647783ca6ba92d0682745120aa75479bccfd24a28899f4c3db",
    9220300: "a8bc65cf1bbaf16e52a22e03845c8f34d79bb33537f47e8ec22c13c418d52565",
}
FEEDBACK_CONDITIONS = ("java_sync", "java_async", "kotlin_entry", "initial_count", "whole_empty", "live_only",
                       "ordinary_identity", "pagination", "unchanged_no_live", "default_untouched")
CERTIFICATE = "93ba270f5521139ecafe4bb638ac5b1198bc548f62d9fd8f8580a079faf5910e"
# Independent DEX role observations, HostLab run 46899278678. The module
# receives no expected class/field/method names when it performs adaptation.
ANCHOR_FINGERPRINTS = {
    9220200: {"update_network": ("50471de80f3e68f8faf8848b5a0652e460014900f56fea74c2d231f4a62a5830", 17),
              "default_quality": ("330b13344c77c77c2e6d6da61457fddd500fb95bf912beb10141d6e422210133", 9)},
    9220300: {"update_network": ("5d8ee30f94d3374312443ec9ee9e734df0c5150b7b763ed3a59a29e20be2b48e", 17),
              "default_quality": ("2bc7b110fdb3ee66a17202c59f9a1de67eba937bfae8722bf529f70829a16eac", 9)},
}
DATASET = "innocent-lab-dev/bilibili-host-apks"
PACKAGE = "com.Bilibili_Innocent_Lab.xposedmodule"
TEST = PACKAGE + ".hook.HostApkCompatibilityInstrumentedTest#"
RUNNER = PACKAGE + ".test/androidx.test.runner.AndroidJUnitRunner"
CACHE = "/data/user/0/" + PACKAGE + "/cache/host-compat"
CHECKS = {
    "full": ("verifyHostApkContracts", "contracts", ("featurePlans", "true", "optionalAdapters", "true", "archiveRefresh", "true")),
    "end_page": ("verifyEndPageAdContracts", "end-page-ad", ("endPageAdExpected", "true")),
    "live_room": ("verifyLiveRoomElementsContracts", "live-room", ()),
    "dynamic_avatar": ("dynamicAvatarSupplementFiltersOnlySelectedRows", "dynamic-avatar", ()),
}


def sample_plan():
    scope = os.environ.get("ART_SCOPE", "full-922")
    if scope not in ("full-922", "dynamic-feedback", "full-922-with-feedback"):
        raise ValueError("unsupported scope")
    plan = {}
    for code, version in VERSIONS.items():
        checks = []
        if version == "9.22.0" and scope != "dynamic-feedback":
            checks.extend(("full", "end_page", "live_room"))
        if scope == "full-922-with-feedback" or scope == "dynamic-feedback" and version != "9.22.0":
            checks.append("dynamic_avatar")
        if checks:
            plan[code] = checks
    return plan


def save(data):
    pending = SUMMARY.with_suffix(".new")
    pending.write_text(json.dumps(data, ensure_ascii=True, indent=2, sort_keys=True) + "\n")
    pending.replace(SUMMARY)


def adb(*args, stdin=None, timeout=120, enforce=True):
    return subprocess.run(["adb", "-s", "emulator-5554", *args], stdin=stdin,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                          timeout=timeout, check=enforce)


def init():
    sha = os.environ["MODULE_SHA"]
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("invalid source")
    save({"schema": 1, "module_sha": sha, "scope": "archive-contracts-only",
          "suite": os.environ.get("ART_SCOPE", "full-922"),
          "device_status": "not_prepared", "samples": {
              str(code): {"version_name": VERSIONS[code], "fixture": "not_verified",
                          "checks": {k: "not_run" for k in checks}} for code, checks in sample_plan().items()}})


def device():
    data = json.loads(SUMMARY.read_text())
    api = adb("shell", "getprop", "ro.build.version.sdk").stdout.strip()
    abi = adb("shell", "getprop", "ro.product.cpu.abi").stdout.strip()
    available = adb("shell", "getprop", "ro.product.cpu.abilist").stdout.decode().strip().split(",")
    bridge = adb("shell", "getprop", "ro.dalvik.vm.native.bridge").stdout.strip()
    if api != b"34" or abi != b"x86_64" or "arm64-v8a" not in available or bridge in (b"", b"0"):
        raise RuntimeError("ARM translation unavailable")
    adb("shell", "cmd", "connectivity", "airplane-mode", "enable")
    adb("shell", "svc", "wifi", "disable")
    adb("shell", "svc", "data", "disable")
    for binary in ("module", "tests"):
        adb("install", "--abi", "arm64-v8a", "-r", "-t", str(ROOT/"module-output"/(binary+".apk")))
    pkg = adb("shell", "dumpsys", "package", PACKAGE).stdout
    if b"primaryCpuAbi=arm64-v8a" not in pkg or RUNNER.encode() not in adb("shell","pm","list","instrumentation").stdout:
        raise RuntimeError("ARM test application not installed")
    adb("shell", "run-as", PACKAGE, "mkdir", "-p", "cache/host-compat")
    data.update(device_status="ready", api_level=34, system_abi="x86_64", app_abi="arm64-v8a",
                arm_translation=True)
    save(data)


def fetch():
    from huggingface_hub import hf_hub_download
    if not os.environ.get("HF_TOKEN"):
        raise RuntimeError("credential missing")
    hostlab.api_private(DATASET)
    index = hostlab.manifest(DATASET, REVISION)
    data = json.loads(SUMMARY.read_text())
    for code in sample_plan():
        sha = SAMPLES[code]
        row = hostlab.select(index, code, sha)
        fixture = Path(hf_hub_download(repo_id=DATASET, repo_type="dataset", filename=row["path"],
                                       revision=REVISION, token=True))
        info = hostlab.identity(fixture)
        expected_abis = ["arm64-v8a"] if VERSIONS[code] == "9.22.0" else row.get("abis")
        if not (info["version_code"] == code and info["version_name"] == VERSIONS[code]
                and info["sha256"] == sha and info["size"] == row["size"]
                and info["certificate_sha256"] == [CERTIFICATE] and
                (not expected_abis or info["abis"] == expected_abis)):
            raise RuntimeError("fixture identity mismatch")
        (ROOT / f"sample-{code}.ref").write_text(str(fixture.resolve()))
        data["samples"][str(code)]["fixture"] = "verified"
        save(data)


def finalize():
    data = json.loads(SUMMARY.read_text())
    outcomes = {"success", "failure", "skipped", "cancelled"}
    data["gate_stages"] = {
        stage.lower(): outcome if outcome in outcomes else "unknown"
        for stage in ("TOOLCHAIN", "BUILD", "DEVICE", "FIXTURES", "AUDIT")
        for outcome in (os.environ.get(stage + "_OUTCOME"),)
    }
    save(data)


def public_ids():
    module = Path("module/Bilibili_Innocent_Lab/app/src")
    def contents(name):
        return next(module.glob("**/" + name)).read_text(encoding="utf-8")
    definitions = contents("DiagnosticCapabilityCatalog.kt") + contents("DiagnosticFeatureRegistry.kt")
    pattern = r'Diagnostic(?:CapabilityDefinition|FeatureDescriptor)\(\s*"([a-z0-9_.]+)"'
    capabilities = set(re.findall(pattern, definitions))
    # Both catalogs also construct control/parent definitions from declared string tables.
    capabilities.update(re.findall(r'"([a-z][a-z0-9_]{2,90})"', definitions))
    checks = set(re.findall(r'check\("([a-z0-9_.]+)"', contents("HostApkCompatibilityInstrumentedTest.kt")))
    anchors = set(re.findall(r'item\(PointFamily\.[A-Z_]+,\s*"([a-z0-9_.]+)"', contents("VersionAdapter.kt")))
    domains = contents("AdaptDomainCatalog.kt").split("val diagnosticIdsByDomain:", 1)[1].split("\n    )", 1)[0]
    anchors.update(re.findall(r'"([a-z][a-z0-9_]*(?:\.[a-z0-9_]+)+)"', domains))
    page_queries = contents("PageBoundaryAdapter.kt").split("val queries =", 1)[1].split("fun diagnostic(", 1)[0]
    page_roles = set(re.findall(r'DexAssistQuery\.([A-Z0-9_]+)', page_queries))
    page_roles.update(re.findall(r'DexAssistQuery\.([A-Z0-9_]+)\s+to\s+"[a-z0-9_]+"', contents("HostCardSemanticAdapter.kt")))
    anchors.update("dex.assist.page_boundary." + name.lower() for name in page_roles)
    chrome_roles = re.findall(r'DexAssistQuery\.[A-Z0-9_]+\s+to\s+"([a-z0-9_]+)"', contents("HomeChromeAdapter.kt"))
    anchors.update("home.chrome." + name for name in chrome_roles)
    for source in (module / "main/java").rglob("*.kt"):
        anchors.update(re.findall(r'"(dex\.assist\.[a-z0-9_.]+)"', source.read_text(encoding="utf-8")))
    # Installer IDs also cover parent plans that have no separate selectable
    # setting. Read only IDs literally declared in the public module's sources.
    installers = set(capabilities)
    for source in (module / "main/java").rglob("*Installer.kt"):
        installers.update(re.findall(r'override val id\s*=\s*"([a-z0-9_.]+)"', source.read_text(encoding="utf-8")))
    return capabilities, checks, anchors, installers


def project(report, capabilities, adapters, anchors, installers):
    # No serialization of arbitrary host-sourced values: IDs must already be in the
    # public module source; all other strings that leave the runner use fixed enums.
    states = {"observed", "direct_member_contract", "runtime_configuration", "requires_separate_environment",
              "no_art_observation", "members_resolved", "partial", "missing", "unverified", "not_reported",
              "skipped", "unsupported", "resolved", "not_resolved", "failed", "incomplete",
              "direct_member_unresolved", "complete_plan_observed", "partial_plan_observed",
              "no_resolved_plan", "not_observed"}
    def state(value):
        return value if isinstance(value, str) and value in states else "unclassified"
    coverage = {}
    counts = collections.Counter()
    for row in report.get("capability_inventory", []):
        observations = row.get("observations", [])
        values = {state((item.get("result") or {}).get("state")) for item in observations}
        direct = row.get("direct_member_contract")
        # Preserve partial/missing even if another case resolved members.
        if isinstance(direct, dict) and type(direct.get("resolved")) is bool:
            values.add("resolved" if direct["resolved"] else "not_resolved")
        for item in observations:
            outcome = item.get("result") or {}
            if outcome.get("state") == "members_resolved" and outcome.get("complete") is False:
                values.add("incomplete")
        bucket = state(row.get("status"))
        counts.update([bucket])
        if row.get("id") in capabilities:
            coverage[row["id"]] = {"status": bucket, "outcomes": sorted(values),
                                   "plan_evidence": state(row.get("plan_evidence"))}
    plans = collections.Counter(state((x.get("result") or {}).get("state")) for x in report.get("feature_plans", []))
    options = report.get("optional_adapters", {})
    plan_ids = {}
    for row in report.get("feature_plans", []):
        identifier = row.get("id")
        if identifier in installers:
            result = row.get("result") or {}
            outcome = state(result.get("state"))
            if outcome == "members_resolved" and result.get("complete") is False:
                outcome = "incomplete"
            per_plan = plan_ids.setdefault(identifier, {})
            per_plan[outcome] = per_plan.get(outcome, 0) + 1
    story = report.get("story_points")
    story_roles = ("preference", "manual", "service_field", "create", "release", "destroy",
                   "integer_default", "policy", "resource", "match")
    public_flags = ("story_points_valid", "story_preference_valid", "story_reparse_ready",
                    "follow_feed_core", "follow_feed_personal", "follow_feed_separator")
    query_states = report.get("story_query_states") or {}
    query_keys = ("STORY_QUALITY_DEFAULT", "STORY_QUALITY_RESOURCE", "STORY_QUALITY_MATCH")
    query_status = {"CANDIDATES", "NO_CODE_PATH", "NATIVE_UNAVAILABLE", "NO_MATCH", "QUERY_FAILED",
                    "TOO_MANY_ARCHIVES", "TOO_MANY_MATCHES", "PREVIOUS_ATTEMPT_UNFINISHED", "UNSUPPORTED_SCHEMA"}
    def anchor_states(key):
        return {r["id"]: r["state"] for r in report.get(key, {}).get("diag", [])
                if r.get("id") in anchors and r.get("state") in {"FOUND", "MISSING", "NOT_APPLICABLE", "NOT_REQUESTED"}}
    direct = report.get("direct_member_contracts", {})
    ogv = {}
    for family in report.get("ogv_families", []):
        key = family.get("id")
        if key not in ("operable", "operable_legacy", "hcards2x2", "vcards3x2", "following",
                       "trending", "double", "upcoming"):
            continue
        count = family.get("points")
        if type(count) is int and 0 <= count <= 256 and type(family.get("applicable")) is bool:
            reason = family.get("reason")
            ogv[key] = {"applicable": family["applicable"], "points": count,
                        "status": "resolved" if count else reason if reason in
                        ("inline-without-modifier-input", "missing-entry", "missing-compose-abi") else "unclassified"}
    title = report.get("free_copy_title_proof") or {}
    title_roles = ("layout", "title_id", "arrow_id", "title_node", "arrow_node", "same_parent",
                   "widget_class", "text_setter")
    mine = report.get("archive_mine_entry") or {}
    mine_result = {k: mine[k] for k in ("query_planned", "fragment_present", "model_types_present", "cached_model")
                   if type(mine.get(k)) is bool}
    for k in ("candidate_count", "one_argument_builders", "two_argument_builders", "group_list_fields",
              "click_owners", "bound_module_entries", "cached_builder_count"):
        if type(mine.get(k)) is int and 0 <= mine[k] <= 4096:
            mine_result[k] = mine[k]
    if "query_state" in mine:
        mine_result["query_state"] = mine["query_state"] if mine["query_state"] in (
            query_status | {"NOT_REQUESTED", "NO_DEX_SOURCE", "UNREADABLE_MEMBERS"}) else "unclassified"
    unresolved = report.get("unresolved_contract_ids")
    missing_summary = {}
    if isinstance(unresolved, list):
        public = anchors | capabilities
        unknown = [i for i in unresolved if not isinstance(i, str) or i not in public]
        missing_summary = {"unresolved_contract_ids": sorted({i for i in unresolved if isinstance(i, str) and i in public}),
                           "unlisted_unresolved_count": len(unknown),
                           "unlisted_unresolved_sha256": sorted({hashlib.sha256(
                               b"hostlab:unresolved-diagnostic:v1\0" + i.encode("utf-8")).hexdigest()
                               for i in unknown if isinstance(i, str)})}
    if type(report.get("module_only_mine_entry_resolved")) is bool:
        missing_summary["module_only_mine_entry_resolved"] = report["module_only_mine_entry_resolved"]
    return {"capability_status_counts": dict(counts), "capabilities": coverage,
            **missing_summary,
            "archive_mine_entry": mine_result,
            "ogv_families": ogv,
            "free_copy_title_proof": {key: title[key] for key in title_roles if type(title.get(key)) is bool},
            "plan_outcomes_by_id": plan_ids, "all_plans_complete": report.get("feature_plan_all_complete") is True,
            "feature_flags": {key: report[key] for key in public_flags if type(report.get(key)) is bool},
            "story_points_present": isinstance(story, dict),
            "story_query_states": {k: query_states[k] if query_states[k] in query_status else "unclassified"
                                   for k in query_keys if k in query_states},
            "story_roles": {key: isinstance(story, dict) and story.get(key) is not None for key in story_roles},
            "quick_anchors": anchor_states("direct_adaptation"), "archive_anchors": anchor_states("adaptation"),
            "direct_checks": {k: v.get("resolved") is True for k, v in direct.items() if k in capabilities},
            "feature_plan_status_counts": dict(plans), "settings_count": len(report.get("settings_inventory", [])),
            "optional_adapters": {key: ("passed" if row.get("passed") is True else "failed")
                                  for key, row in options.items() if key in adapters}}


def audit():
    data = json.loads(SUMMARY.read_text())
    allowed, adapters, anchors, installers = public_ids()
    failed = False
    for code, checks in sample_plan().items():
        sha = SAMPLES[code]
        sample = data["samples"][str(code)]
        if sample["fixture"] != "verified":
            raise RuntimeError("unverified fixture")
        remote_apk = CACHE + f"/{code}.apk"
        ref = ROOT / f"sample-{code}.ref"
        with Path(ref.read_text()).open("rb") as stream:
            adb("shell", "-T", f"run-as {PACKAGE} sh -c 'cat > {remote_apk} && chmod 444 {remote_apk}'",
                stdin=stream, timeout=240)
        for check in checks:
            method, suffix, args = CHECKS[check]
            sample["checks"][check] = "running"
            save(data)
            try:
                # Never install or launch the host. Only run the module's named archive tests.
                options = iter(["hostApk", remote_apk, "hostVersionCode", str(code), "hostSha256", sha, *args])
                params = [v for key, value in zip(options, options) for v in ("-e", key, value)]
                response = adb("shell", "am", "instrument", "--abi", "arm64-v8a", "-w", "-r",
                               "-e", "class", TEST+method, *params, RUNNER, timeout=900, enforce=False)
                text = response.stdout
                ok = (response.returncode == 0 and method.encode() in text and b"OK (1 test)" in text
                      and b"INSTRUMENTATION_STATUS_CODE: -" not in text)
                if not ok:
                    markers = (
                        (b"UnsatisfiedLinkError", "native_library"),
                        (b"OutOfMemoryError", "memory"),
                        (b"ClassNotFoundException", "class_loading"),
                        (b"Unresolved host contracts", "unresolved_anchors"),
                        (b"Invalid adaptation cache contract", "cache_contract"),
                        (b"Process crashed", "process_crash"),
                        (b"INSTRUMENTATION_FAILED", "instrumentation_launch"),
                        (b"AssertionError", "assertion"),
                    )
                    sample.setdefault("failure_stage", {})[check] = next(
                        (label for marker, label in markers if marker in text), "instrumentation")
                raw = adb("exec-out", "run-as", PACKAGE, "cat", CACHE+f"/{code}-{suffix}.json", enforce=False).stdout
                if len(raw) > 20_000_000:
                    raise ValueError("oversized receipt")
                report = json.loads(raw)
                if report.get("version_code") != code or report.get("version_name") != VERSIONS[code] or report.get("sha256") != sha:
                    raise ValueError("unbound receipt")
                if check == "full":
                    sample["coverage"] = project(report, allowed, adapters, anchors, installers)
                    resolved = report.get("archive_anchor_descriptors", {})
                    comparisons = {
                        role: (isinstance(resolved.get(role), dict) and
                               resolved[role].get("sha256") == digest and
                               resolved[role].get("modifiers") == modifiers)
                        for role, (digest, modifiers) in ANCHOR_FINGERPRINTS[code].items()
                    }
                    sample["dexq_anchor_match"] = comparisons
                    refresh = report.get("quality_refresh_plan") or {}
                    expected = {"cold_registrations": 1, "after_refresh": 2, "after_repeat": 2}
                    sample["quality_refresh_plan"] = {k: refresh[k] for k in expected
                        if type(refresh.get(k)) is int and 0 <= refresh[k] <= 256}
                    sample["quality_refresh_plan"]["verified"] = refresh.get("verified") is True
                    sample["quality_plan_refresh_match"] = (
                        refresh.get("verified") is True and all(
                            type(refresh.get(k)) is int and refresh[k] == v for k, v in expected.items()
                        )
                    )
                    if not all(comparisons.values()):
                        sample.setdefault("failure_stage", {})[check] = "independent_dexq_roles"
                    elif not sample["quality_plan_refresh_match"]:
                        sample.setdefault("failure_stage", {})[check] = "quality_plan_refresh"
                    ok = ok and all(comparisons.values()) and sample["quality_plan_refresh_match"]
                    binding = report.get("ogv_double_binding") or {}
                    family = sample["coverage"]["ogv_families"].get("double", {})
                    double_conditions = {
                        "single_applicable_leaf": family.get("applicable") is True and family.get("points") == 1,
                        "dexq_descriptor": binding.get("sha256") == DOUBLE_FEED_SHA[code] and binding.get("modifiers") == 25,
                        "modifier_slots": [binding.get(k) for k in ("modifier_index", "composer_index", "changed_index")] == [3, 4, 5],
                        "no_default_mask": binding.get("has_defaults") is False,
                    }
                    sample["ogv_double_conditions"] = double_conditions
                    if not all(double_conditions.values()):
                        sample.setdefault("failure_stage", {}).setdefault(check, "ogv_double_binding")
                    ok = ok and all(double_conditions.values())
                    ok = ok and all(report.get(key) for key in ("direct_adaptation", "adaptation",
                        "capability_inventory", "settings_inventory", "direct_member_contracts", "optional_adapters"))
                elif check == "dynamic_avatar":
                    conditions = {key: report.get(key) is True for key in FEEDBACK_CONDITIONS}
                    sample["dynamic_avatar_proof"] = conditions
                    ok = ok and all(conditions.values())
                ok = ok and report.get("passed") is True
                sample["checks"][check] = "passed" if ok else "contract_failed"
            except subprocess.TimeoutExpired:
                sample["checks"][check] = "timed_out"
                adb("shell", "am", "force-stop", PACKAGE, enforce=False)
            except (ValueError, TypeError, KeyError, subprocess.SubprocessError):
                sample["checks"][check] = "missing_or_invalid_receipt"
            failed |= sample["checks"][check] != "passed"
            save(data)
            print(f"{code} {check} {sample['checks'][check]}", flush=True)
        adb("shell", "run-as", PACKAGE, "rm", "-f", remote_apk)
    if failed:
        raise RuntimeError("one or more qualification cases failed")


if __name__ == "__main__":
    commands = {"init": init, "device": device, "fetch": fetch, "audit": audit, "finalize": finalize}
    action = sys.argv[1]
    try:
        commands[action]()
    except Exception as error:
        # Never forward subprocess output, URLs, exception text, or fixture paths.
        print(f"Host ART {action} failed ({type(error).__name__})", file=sys.stderr)
        sys.exit(1)
