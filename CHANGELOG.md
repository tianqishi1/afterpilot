# Changelog

All notable changes to this project will be documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Release-drill demo GIF (`assets/demo.gif`, real offline output: shadow -> canary -> guardrail auto-rollback) embedded in both READMEs.

## [0.1.0] - 2026-11-29

First tagged release.

### Added

- Production-grade after-sales ticket agent: deterministic state machine + single agent loop + real MCP stdio tools; Pydantic-validated actions with repair loop.
- Money boundary: allowlist -> JSON Schema -> intent log -> policy engine -> idempotent execution (query-before-retry); approvals bound to `payload_hash`; unknown state escalates, never blind-retry.
- Chaos invariant: kill -9 after downstream commit but before worker checkpoint -> lease expiry resume with **no double refund** (tests/test_chaos.py).
- Three-layer eval regression gate (unit / scenario / redteam + holdout), pinned baseline; LLM judge calibration (Cohen's kappa >= 0.7) with human-label seeds.
- Human-correction -> candidate eval case closed loop; DB lease queue (sqlite dev / PG SKIP LOCKED); DB spans trace (OTel shape); per-effective-resolution cost ledger; /metrics.
- Zero-build ops console (chat / queue / approvals / trace / evals / cost / closed loop / KB / release); YAML platformization; shadow -> canary -> auto-rollback release drill.
- 27 tests (unit / integration / chaos / redteam / eval gate); CI with eval gate; production compose (Postgres + Prometheus + Grafana).
- AI-native boundary system: AGENTS.md (hard limits / risk tiers / Ask-first) + 7 ADRs + postmortem template; `docs/specs/` requirement template; `docs/badcases/` backflow entry.
- Apache-2.0 license, bilingual README (简体中文 / English).
