# Hi 👋, I'm Pham Thanh Nam (Brixton)

**Systems & AI Infrastructure Engineer** · **Rust / Python / TypeScript / Go** · **MCP & Agent Security** · **Open Source Contributor**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=3000&pause=1000&center=true&color=00D4AA&width=620&lines=Rust+systems+%26+AI+agent+infrastructure;MCP+gateways%2C+replay+proxies+%26+sandboxes;PyO3+native+engines+%26+edge+SaaS+products" />
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=3000&pause=1000&center=true&color=0F766E&width=620&lines=Rust+systems+%26+AI+agent+infrastructure;MCP+gateways%2C+replay+proxies+%26+sandboxes;PyO3+native+engines+%26+edge+SaaS+products" alt="Typing SVG" />
  </picture>
</p>

---

## 🚀 About Me

| | |
|---|---|
| **🎯 Focus** | Local-first **Rust** security & AI agent infra, native **PyO3** parsers, and end-to-end edge SaaS |
| **🔒 Security & Evals** | MCP gateways, sandbox network/TLS boundaries, prompt-injection defenses, deterministic replay, and CV anti-spoofing |
| **🤝 Open to** | Remote engineering roles & contracts worldwide — Rust/Python/TS/Go systems, AI agent/MCP infra, security, and browser/scraping automation |
| **📫 Reach Me** | [brixtonpham.dev@gmail.com](mailto:brixtonpham.dev@gmail.com) · [X (@brixtonpham)](https://x.com/brixtonpham) · [Upwork](https://www.upwork.com/freelancers/brixtonpham) |
| **🌍 Location** | Hanoi, Vietnam (UTC+7 · daily US & EU overlap) |
| **⚡ Fun Fact** | Playable Vietnamese **Ô ăn quan** board at the bottom of this README powered by GitHub Actions |

---

## 🧪 My Own Systems & Shipped Products

### Flagship Open-Source Systems

| Project | What it does | Stack |
|---------|--------------|-------|
| [**wardbox**](https://github.com/brixtonpham/wardbox) | Zero-unsafe Rust local-first Mail & Calendar daemon, Unix CLI, and prompt-injection-hardened MCP gateway (`4 KB` MCP tool schema, `socks5h`/HTTP proxy routing, SHA-256 HITL outbox, `0.14–0.46 ms` offline Turso search) | `Rust` `MCP` `OAuth 2.1` `Turso` |
| [**agentvcr**](https://github.com/brixtonpham/agentvcr) | `1.87 MiB` single-binary Rust (no async runtime) HTTP/SSE/stdio MCP flight recorder, `0.042 ms` p50 offline replayer, fault injector, fail-closed secret redactor, and semantic trajectory differ · [![Release](https://img.shields.io/github/v/release/brixtonpham/agentvcr?style=flat-square&color=0F766E)](https://github.com/brixtonpham/agentvcr/releases) [![Downloads](https://img.shields.io/github/downloads/brixtonpham/agentvcr/total?style=flat-square&label=downloads&color=2563EB)](https://github.com/brixtonpham/agentvcr/releases) | `Rust` `MCP` `Proxy` `CI` |
| [**silicon-face**](https://github.com/brixtonpham/silicon-face) | Apple Silicon real-time CV engine (`46.7 FPS`, Rust + Metal + CoreML + GPUI) paired with a 9-gate Python ONNX anti-deepfake forensics & liveness lab | `Rust` `Metal` `CoreML` `Python` `ONNX` |
| [**blendfleet**](https://github.com/brixtonpham/blendfleet) | Distributed Blender render farm routing frames across ephemeral Google Colab, Kaggle, and local Apple Silicon / NVIDIA GPUs | `Python` `GPU` `Blender` |
| [**spaceward**](https://github.com/brixtonpham/spaceward) | Native Swift macOS menu-bar utility to name desktops, snap windows with hotkeys, and monitor live free RAM | `Swift` `macOS` |

### Live Production Product

| Product | What it does | Stack |
|---------|--------------|-------|
| [**thuvienthayco.com**](https://thuvienthayco.com) | Vietnamese K-12 teacher platform serving 20,400+ verified items backed by deterministic Python AST checks & 3-tier LLM-as-Judge quality pipelines | `React` `Hono` `Cloudflare Workers` `Python` `VietQR` |

### Published PyPI Rust Engines (PyO3)

Drop-in Rust replacements shipping prebuilt wheels and verified against upstream Python test suites (**5,442** organic 30d / **1,934** 7d downloads via PyPI Stats, verified `2026-12-31`):

| Package | Replaces | Highlights | 30d (7d) | Live Version & Downloads |
|---------|----------|------------|---------:|--------------------------|
| [**rsqlparse**](https://github.com/brixtonpham/rsqlparse) | `sqlparse` | Zero-dependency, linear-time `O(n)` parser (no backtracking regex) · up to 78x faster · 537/537 upstream tests | **891** (30) | [![PyPI](https://img.shields.io/pypi/v/rsqlparse?style=flat-square&color=0F766E)](https://pypi.org/project/rsqlparse/) [![Monthly](https://img.shields.io/pypi/dm/rsqlparse?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/rsqlparse) [![Total](https://static.pepy.tech/badge/rsqlparse)](https://pepy.tech/project/rsqlparse) |
| [**json-repair-rs**](https://github.com/brixtonpham/json-repair-rs) | `json-repair` | Zero-dependency Rust drop-in · up to 44x faster · 100% upstream core test pass rate | **536** (38) | [![PyPI](https://img.shields.io/pypi/v/json-repair-rs?style=flat-square&color=0F766E)](https://pypi.org/project/json-repair-rs/) [![Monthly](https://img.shields.io/pypi/dm/json-repair-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/json-repair-rs) [![Total](https://static.pepy.tech/badge/json-repair-rs)](https://pepy.tech/project/json-repair-rs) |
| [**ftfy-rs**](https://github.com/brixtonpham/ftfy-rs) | `ftfy` | Zero-dependency Rust mojibake fixer · up to 33x faster · 336/336 upstream tests | **882** (36) | [![PyPI](https://img.shields.io/pypi/v/ftfy-rs?style=flat-square&color=0F766E)](https://pypi.org/project/ftfy-rs/) [![Monthly](https://img.shields.io/pypi/dm/ftfy-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/ftfy-rs) [![Total](https://static.pepy.tech/badge/ftfy-rs)](https://pepy.tech/project/ftfy-rs) |
| [**jmespath-rs**](https://github.com/brixtonpham/jmespath-rs) | `jmespath` | Direct PyO3 traversal, zero reference cycles, GIL-free `search_json` | **987** (58) | [![PyPI](https://img.shields.io/pypi/v/jmespath-rs?style=flat-square&color=0F766E)](https://pypi.org/project/jmespath-rs/) [![Monthly](https://img.shields.io/pypi/dm/jmespath-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/jmespath-rs) [![Total](https://static.pepy.tech/badge/jmespath-rs)](https://pepy.tech/project/jmespath-rs) |
| [**tomlkit-rs**](https://github.com/brixtonpham/tomlkit-rs) | `tomlkit` | Style-preserving Rust drop-in backed by `toml_edit` and PyO3 | **422** (48) | [![PyPI](https://img.shields.io/pypi/v/tomlkit-rs?style=flat-square&color=0F766E)](https://pypi.org/project/tomlkit-rs/) [![Monthly](https://img.shields.io/pypi/dm/tomlkit-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/tomlkit-rs) [![Total](https://static.pepy.tech/badge/tomlkit-rs)](https://pepy.tech/project/tomlkit-rs) |
| [**markdown-it-rs**](https://github.com/brixtonpham/markdown-it-rs) | `markdown-it-py` | Zero-unsafe Rust drop-in · up to 85x single-doc / 311x Rayon batch | **349** (349) | [![PyPI](https://img.shields.io/pypi/v/markdown-it-rs?style=flat-square&color=0F766E)](https://pypi.org/project/markdown-it-rs/) [![Monthly](https://img.shields.io/pypi/dm/markdown-it-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/markdown-it-rs) [![Total](https://static.pepy.tech/badge/markdown-it-rs)](https://pepy.tech/project/markdown-it-rs) |
| [**email-validator-rs**](https://github.com/brixtonpham/email-validator-rs) | `email-validator` | RFC-compliant Rust drop-in · up to 96x faster validation & normalization | **360** (360) | [![PyPI](https://img.shields.io/pypi/v/email-validator-rs?style=flat-square&color=0F766E)](https://pypi.org/project/email-validator-rs/) [![Monthly](https://img.shields.io/pypi/dm/email-validator-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/email-validator-rs) [![Total](https://static.pepy.tech/badge/email-validator-rs)](https://pepy.tech/project/email-validator-rs) |
| [**mistune-rs**](https://github.com/brixtonpham/mistune-rs) | `mistune` | Linear-time Rust Markdown parser · up to 46x single-doc / 212x RAG batch | **358** (358) | [![PyPI](https://img.shields.io/pypi/v/mistune-rs?style=flat-square&color=0F766E)](https://pypi.org/project/mistune-rs/) [![Monthly](https://img.shields.io/pypi/dm/mistune-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/mistune-rs) [![Total](https://static.pepy.tech/badge/mistune-rs)](https://pepy.tech/project/mistune-rs) |
| [**wcmatch-rs**](https://github.com/brixtonpham/wcmatch-rs) | `wcmatch` | Linear-time, ReDoS-hardened Rust glob/fnmatch · up to 25x faster w/ Rayon | **336** (336) | [![PyPI](https://img.shields.io/pypi/v/wcmatch-rs?style=flat-square&color=0F766E)](https://pypi.org/project/wcmatch-rs/) [![Monthly](https://img.shields.io/pypi/dm/wcmatch-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/wcmatch-rs) [![Total](https://static.pepy.tech/badge/wcmatch-rs)](https://pepy.tech/project/wcmatch-rs) |
| [**langchain-text-splitters-rs**](https://github.com/brixtonpham/langchain-text-splitters-rs) | `langchain-text-splitters` | GIL-released Rust chunker backed by Rayon · up to 4.9x faster RAG batch | **321** (321) | [![PyPI](https://img.shields.io/pypi/v/langchain-text-splitters-rs?style=flat-square&color=0F766E)](https://pypi.org/project/langchain-text-splitters-rs/) [![Monthly](https://img.shields.io/pypi/dm/langchain-text-splitters-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/langchain-text-splitters-rs) [![Total](https://static.pepy.tech/badge/langchain-text-splitters-rs)](https://pepy.tech/project/langchain-text-splitters-rs) |

<sub>Also prototyping linear-time NAPI-RS ports (<a href="https://github.com/brixtonpham/sanitize-html-rs">sanitize-html-rs</a>, <a href="https://github.com/brixtonpham/marked-rs">marked-rs</a>, <a href="https://github.com/brixtonpham/fast-xml-parser-rs">fast-xml-parser-rs</a>, <a href="https://github.com/brixtonpham/jsdiff-rs">jsdiff-rs</a>, <a href="https://github.com/brixtonpham/qs-rs">qs-rs</a>) targeting backtracking-regex DoS, OOM, and prototype-pollution classes.</sub>

---

## 📦 Open Source — Merged Upstream

### 🏆 Core & Top-14 Contributors

Ranked inside the live GitHub sidebar Top-14 contributors across **9** active open-source projects (verified `2026-12-31`):

| Project | Stars | Rank | Commits | Lang | Focus | Proof |
|---------|------:|------|--------:|------|-------|-------|
| [**erkamyaman/rust-anything**](https://github.com/erkamyaman/rust-anything) | ★ 18.9k | **`#6`** | **121** | `Rust` | Multi-language project discovery (Go, Kotlin, Java, C#, Swift, PowerShell, Ruby, C, Python) & hotpath replay | [contributors](https://github.com/erkamyaman/rust-anything/graphs/contributors) · [PRs](https://github.com/erkamyaman/rust-anything/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**EL4CTEO/fast-anything**](https://github.com/EL4CTEO/fast-anything) | ★ 8.7k | **`#5`** | **10** | `Rust` / `TS` | Package-manager argv parsing, Windows shim probes & TS analysis | [contributors](https://github.com/EL4CTEO/fast-anything/graphs/contributors) · [PRs](https://github.com/EL4CTEO/fast-anything/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**VUILabsAI/Luna-Translator**](https://github.com/VUILabsAI/Luna-Translator) | ★ 8.6k | **`#6`** | **6** | `TypeScript` | WAV replay cursor, live-sharing session guards & history persistence | [contributors](https://github.com/VUILabsAI/Luna-Translator/graphs/contributors) · [PRs](https://github.com/VUILabsAI/Luna-Translator/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**rlaope/oh-my-hermes**](https://github.com/rlaope/oh-my-hermes) | ★ 7.0k | **`#12`** | **18** | `Python` | Unattended PR delivery gate, git option guards & DAG batch linting | [contributors](https://github.com/rlaope/oh-my-hermes/graphs/contributors) · [PRs](https://github.com/rlaope/oh-my-hermes/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**pierridotite/mobile-agent-testers**](https://github.com/pierridotite/mobile-agent-testers) | ★ 5.9k | **`#3`** | **32** | `Python` | Symlink/path-traversal hardening, secret scrubbing & agent trace parsers | [contributors](https://github.com/pierridotite/mobile-agent-testers/graphs/contributors) · [PRs](https://github.com/pierridotite/mobile-agent-testers/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**fallow-rs/fallow**](https://github.com/fallow-rs/fallow) | ★ 5.6k | **`#7`** | **10** | `Rust` | Built-in Analog plugin, Bun `import.meta` & Vitest mock classifiers | [contributors](https://github.com/fallow-rs/fallow/graphs/contributors) · [PRs](https://github.com/fallow-rs/fallow/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**msoedov/agentic_security**](https://github.com/msoedov/agentic_security) | ★ 2.1k | **`#15`** | **8** | `Python` | `sys.addaudithook` DNS & `sendmsg` socket sandbox escape fixes | [contributors](https://github.com/msoedov/agentic_security/graphs/contributors) · [PRs](https://github.com/msoedov/agentic_security/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**erkamyaman/safe-anything**](https://github.com/erkamyaman/safe-anything) | ★ 1.4k | **`#5`** | **26** | `Rust` | Go `CommandContext`, shell injection & sensitive-file scanner rules | [contributors](https://github.com/erkamyaman/safe-anything/graphs/contributors) · [PRs](https://github.com/erkamyaman/safe-anything/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**gotempsh/temps**](https://github.com/gotempsh/temps) | ★ 1.2k | **`#12`** | **3** | `Rust` | SSRF URL validation, NUL-byte middleware & email syntax checks | [contributors](https://github.com/gotempsh/temps/graphs/contributors) · [PRs](https://github.com/gotempsh/temps/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**Valen-Team/open-skydive**](https://github.com/Valen-Team/open-skydive) | ★ 0.9k | **`#11`** | **9** | `JavaScript` | macOS AX accessibility bindings, OCR abort & SpeechPool drain guards | [contributors](https://github.com/Valen-Team/open-skydive/graphs/contributors) · [PRs](https://github.com/Valen-Team/open-skydive/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |

### Selected Flagship Merges

Additional merged upstream fixes across AI sandboxes, coding agents, MCP SDKs, and developer tooling:

| Project | What I fixed | Lang | PR |
|---------|--------------|------|----|
| [**affaan-m/ECC**](https://github.com/affaan-m/ECC) ★ 332.3k | Allowed safe file, branch, and test-runner names containing `truncate` in gateguard | `JavaScript` | [#4509](https://github.com/affaan-m/ECC/pull/4509) |
| [**BaaRai/ARTEX**](https://github.com/BaaRai/ARTEX) ★ 60.0k | Migrated `log.Printf` calls to structured `log/slog` across agent and cmd packages | `Go` | [#533](https://github.com/BaaRai/ARTEX/pull/533) |
| [**can1357/oh-my-pi**](https://github.com/can1357/oh-my-pi) ★ 42.3k | Aborted stalled `readBoundedBody` streams and kept `withTimeout` promises observed on pre-aborted signals (2 merged) | `TypeScript` | [#23355](https://github.com/can1357/oh-my-pi/pull/23355) · [all](https://github.com/can1357/oh-my-pi/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**tangency-labs/solidcraft**](https://github.com/tangency-labs/solidcraft) ★ 23.8k | Moved `turn_to_parallel` and `tapered_flange_ends` across solidcore frame layers | `Rust` | [#21525](https://github.com/tangency-labs/solidcraft/pull/21525) |
| [**kingcharleslzy-ai/dsh-purge**](https://github.com/kingcharleslzy-ai/dsh-purge) ★ 23.5k | Redacted auth credentials in drill reports and hardened symlink overlap checks in skills (2 merged) | `JavaScript` | [#521](https://github.com/kingcharleslzy-ai/dsh-purge/pull/521) · [all](https://github.com/kingcharleslzy-ai/dsh-purge/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**ersinkoc/phonebox**](https://github.com/ersinkoc/phonebox) ★ 21.3k | Scaled media playback position by active playback rate | `JavaScript` | [#621](https://github.com/ersinkoc/phonebox/pull/621) |
| [**opensandbox-group/OpenSandbox**](https://github.com/opensandbox-group/OpenSandbox) ★ 18.7k | Reused persistent Jupyter kernel WebSockets per context and hardened session-scoped egress checks (2 merged) | `Go` | [#3228](https://github.com/opensandbox-group/OpenSandbox/pull/3228) · [all](https://github.com/opensandbox-group/OpenSandbox/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**MODSetter/SurfSense**](https://github.com/MODSetter/SurfSense) ★ 17.7k | Removed unread `template.system_role` and `llama.cpp` run-arg mismatches in local runtime | `Python` | [#2466](https://github.com/MODSetter/SurfSense/pull/2466) |
| [**ast-grep/ast-grep**](https://github.com/ast-grep/ast-grep) ★ 17.3k | Updated `last_end_line` when merging adjacent CLI matches | `Rust` | [#3209](https://github.com/ast-grep/ast-grep/pull/3209) |
| [**kalil0321/reverse-api-engineer**](https://github.com/kalil0321/reverse-api-engineer) ★ 16.2k | Percent-encoded REPL link targets, guarded health checks, and handled escaped quotes in secret scans (3 merged) | `Python` | [#354](https://github.com/kalil0321/reverse-api-engineer/pull/354) · [all](https://github.com/kalil0321/reverse-api-engineer/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**alvinunreal/oh-my-opencode-slim**](https://github.com/alvinunreal/oh-my-opencode-slim) ★ 10.7k | Scoped managed worktree ignores to `.git/info/exclude`, TUI/ast-grep & harness fixes (8 merged) | `TypeScript` | [#2041](https://github.com/alvinunreal/oh-my-opencode-slim/pull/2041) · [all](https://github.com/alvinunreal/oh-my-opencode-slim/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |
| [**sqlfluff/sqlfluff**](https://github.com/sqlfluff/sqlfluff) ★ 10.1k | Ported CP02, CP05, and CV02 lint rules to the Rust engine (3 merged) | `Rust` | [#9455](https://github.com/sqlfluff/sqlfluff/pull/9455) · [all](https://github.com/sqlfluff/sqlfluff/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged) |

<p>
  <sub>
  <!-- OSS-WORK:START -->
  Merged upstream in <a href="https://github.com/affaan-m/ECC/pulls?q=is:pr%20author:brixtonpham%20is:merged">ECC</a>, <a href="https://github.com/BaaRai/ARTEX/pulls?q=is:pr%20author:brixtonpham%20is:merged">ARTEX</a>, <a href="https://github.com/can1357/oh-my-pi/pulls?q=is:pr%20author:brixtonpham%20is:merged">oh-my-pi</a>, <a href="https://github.com/tangency-labs/solidcraft/pulls?q=is:pr%20author:brixtonpham%20is:merged">solidcraft</a>, <a href="https://github.com/kingcharleslzy-ai/dsh-purge/pulls?q=is:pr%20author:brixtonpham%20is:merged">dsh-purge</a>, <a href="https://github.com/ersinkoc/phonebox/pulls?q=is:pr%20author:brixtonpham%20is:merged">phonebox</a> and <a href="https://github.com/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged+-user%3Abrixtonpham">39 more</a>
  <!-- OSS-WORK:END -->
  </sub>
</p>

---

## 📈 Impact

Public upstream contributions counted via the GitHub API on 2026-12-31:

| Metric | Details |
|--------|---------|
| **268** merged public upstream PRs | Across **45+** external repositories (**87%+** merge rate on resolved external PRs) · [browse all](https://github.com/pulls?q=is%3Apr+author%3Abrixtonpham+is%3Amerged+-user%3Abrixtonpham) |
| **9** Top-14 contributor ranks | `#6` `rust-anything` (18.9k★, 121 commits) · `#3` `mobile-agent-testers` (5.9k★) · `#5` `fast-anything` (8.7k★) & `safe-anything` · `#6` `Luna-Translator` (8.6k★) · `#7` `fallow` (5.6k★) · `#11` `open-skydive` · `#12` `oh-my-hermes` (7.0k★) & `temps` |
| **4** languages shipped upstream | **Rust** (`rust-anything`, `fallow`, `safe-anything`, `fast-anything`, `temps`, `sqlfluff`, `microsandbox`, `rust-sdk`, `smolvm`, `maturin`) · **Go** (`OpenSandbox`, `radar`, `motty`) · **Python** (`mobile-agent-testers`, `oh-my-hermes`, `agentic_security`, `SurfSense`) · **TypeScript** (`oh-my-pi`, `Luna-Translator`, `oh-my-opencode-slim`) |
| **Shipped artifacts** | **10** published PyPI Rust wheels (**5,442** organic 30d downloads: `jmespath-rs`, `rsqlparse`, `ftfy-rs`, `json-repair-rs`, `tomlkit-rs`, `email-validator-rs`, `mistune-rs`, `markdown-it-rs`, `wcmatch-rs`, `langchain-text-splitters-rs`) · **1** live production platform (`20,400+` verified items) · **5** flagship open-source tools |

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=brixtonpham&theme=tokyonight&hide_border=true" />
    <img height="165" src="https://streak-stats.demolab.com/?user=brixtonpham&theme=default&hide_border=true" alt="GitHub Streak" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=brixtonpham&layout=compact&theme=tokyonight&hide_border=true&langs_count=8" />
    <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=brixtonpham&layout=compact&theme=default&hide_border=true&langs_count=8" alt="Top Languages" />
  </picture>
</div>

---

## 🛠️ Tech Stack

### 🦀 Systems, AI Infra & Native Bindings
![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)
![Swift](https://img.shields.io/badge/Swift-F05138?style=for-the-badge&logo=swift&logoColor=white)
![MCP](https://img.shields.io/badge/Model_Context_Protocol-111827?style=for-the-badge&logo=modelcontextprotocol&logoColor=00D4AA)
![PyO3](https://img.shields.io/badge/PyO3_%2F_Maturin-0F766E?style=for-the-badge&logo=rust&logoColor=white)
![NAPI-RS](https://img.shields.io/badge/NAPI--RS-111827?style=for-the-badge&logo=nodedotjs&logoColor=68A063)
![ONNX Runtime](https://img.shields.io/badge/ONNX_Runtime-005CED?style=for-the-badge&logo=onnx&logoColor=white)
![Apple Metal](https://img.shields.io/badge/Apple_Metal_%2F_CoreML-111111?style=for-the-badge&logo=apple&logoColor=white)

### 🌐 Full-Stack, Edge & Automation
![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Hono](https://img.shields.io/badge/Hono-E36002?style=for-the-badge&logo=hono&logoColor=white)
![Cloudflare Workers](https://img.shields.io/badge/Cloudflare_Workers-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)
![Drizzle ORM](https://img.shields.io/badge/Drizzle_ORM-C5F74F?style=for-the-badge&logo=drizzle&logoColor=black)
![SQLite](https://img.shields.io/badge/SQLite_%2F_Turso-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Playwright / CDP](https://img.shields.io/badge/Playwright_%2F_CDP-111827?style=for-the-badge&logo=googlechrome&logoColor=4285F4)
![Claude Code](https://img.shields.io/badge/Claude_Code-111827?style=for-the-badge&logo=claude&logoColor=D97757)

---

## 🤝 Let's Connect

<div align="center">

[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:brixtonpham.dev@gmail.com)
[![X](https://img.shields.io/badge/X-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/brixtonpham)
[![Upwork](https://img.shields.io/badge/Upwork-14A800?style=for-the-badge&logo=upwork&logoColor=white)](https://www.upwork.com/freelancers/brixtonpham)

</div>

---

<details>
<summary>📋 <strong>Repository Index</strong> (25 original repos · 63 upstream forks)</summary>

**Flagship systems, published PyPI packages & tools:**

| # | Repository | Language | Description | Live Downloads / Usage |
|---|------------|----------|-------------|------------------------|
| 1 | [wardbox](https://github.com/brixtonpham/wardbox) | Rust | Local-first Mail & Calendar daemon and prompt-injection-hardened MCP gateway | [![Stars](https://img.shields.io/github/stars/brixtonpham/wardbox?style=flat-square&color=111827)](https://github.com/brixtonpham/wardbox) |
| 2 | [agentvcr](https://github.com/brixtonpham/agentvcr) | Rust | Deterministic MCP flight recorder, replayer, fault injector & secret redactor | [![Release](https://img.shields.io/github/v/release/brixtonpham/agentvcr?style=flat-square&color=0F766E)](https://github.com/brixtonpham/agentvcr/releases) [![Downloads](https://img.shields.io/github/downloads/brixtonpham/agentvcr/total?style=flat-square&label=downloads&color=2563EB)](https://github.com/brixtonpham/agentvcr/releases) |
| 3 | [silicon-face](https://github.com/brixtonpham/silicon-face) | Rust / Python | Apple Silicon Metal/CoreML CV engine + 9-gate ONNX anti-deepfake forensics | [![Stars](https://img.shields.io/github/stars/brixtonpham/silicon-face?style=flat-square&color=111827)](https://github.com/brixtonpham/silicon-face) |
| 4 | [rsqlparse](https://github.com/brixtonpham/rsqlparse) | Rust | Linear-time `O(n)` Rust drop-in for Python `sqlparse` (PyPI) | [![Monthly](https://img.shields.io/pypi/dm/rsqlparse?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/rsqlparse) [![Total](https://static.pepy.tech/badge/rsqlparse)](https://pepy.tech/project/rsqlparse) |
| 5 | [json-repair-rs](https://github.com/brixtonpham/json-repair-rs) | Rust | Zero-dependency Rust drop-in for Python `json-repair` (PyPI) | [![Monthly](https://img.shields.io/pypi/dm/json-repair-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/json-repair-rs) [![Total](https://static.pepy.tech/badge/json-repair-rs)](https://pepy.tech/project/json-repair-rs) |
| 6 | [ftfy-rs](https://github.com/brixtonpham/ftfy-rs) | Rust | Zero-dependency Rust drop-in for Python `ftfy` (PyPI) | [![Monthly](https://img.shields.io/pypi/dm/ftfy-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/ftfy-rs) [![Total](https://static.pepy.tech/badge/ftfy-rs)](https://pepy.tech/project/ftfy-rs) |
| 7 | [jmespath-rs](https://github.com/brixtonpham/jmespath-rs) | Rust | Direct PyO3 Rust drop-in for Python `jmespath` (PyPI) | [![Monthly](https://img.shields.io/pypi/dm/jmespath-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/jmespath-rs) [![Total](https://static.pepy.tech/badge/jmespath-rs)](https://pepy.tech/project/jmespath-rs) |
| 8 | [tomlkit-rs](https://github.com/brixtonpham/tomlkit-rs) | Rust | Style-preserving Rust drop-in for Python `tomlkit` (PyPI) | [![Monthly](https://img.shields.io/pypi/dm/tomlkit-rs?style=flat-square&label=monthly&color=2563EB)](https://pypistats.org/packages/tomlkit-rs) [![Total](https://static.pepy.tech/badge/tomlkit-rs)](https://pepy.tech/project/tomlkit-rs) |
| 9 | [blendfleet](https://github.com/brixtonpham/blendfleet) | Python | Distributed Blender render farm for Colab, Kaggle & local GPUs | [![Stars](https://img.shields.io/github/stars/brixtonpham/blendfleet?style=flat-square&color=111827)](https://github.com/brixtonpham/blendfleet) |
| 10 | [spaceward](https://github.com/brixtonpham/spaceward) | Swift | macOS desktop naming, window hotkeys & live free-RAM menu-bar app | [![Stars](https://img.shields.io/github/stars/brixtonpham/spaceward?style=flat-square&color=111827)](https://github.com/brixtonpham/spaceward) |
| 11 | [timkeypro-skills](https://github.com/brixtonpham/timkeypro-skills) | JavaScript | Open video workflow skills for Claude | [![Stars](https://img.shields.io/github/stars/brixtonpham/timkeypro-skills?style=flat-square&color=111827)](https://github.com/brixtonpham/timkeypro-skills) |
| 12 | [muse2api-cli](https://github.com/brixtonpham/muse2api-cli) | Python | Unofficial CLI for generating Muse videos and images | [![Stars](https://img.shields.io/github/stars/brixtonpham/muse2api-cli?style=flat-square&color=111827)](https://github.com/brixtonpham/muse2api-cli) |
| 13 | [brixtonpham](https://github.com/brixtonpham/brixtonpham) | Python | Profile README, automated OSS activity sync & interactive Ô ăn quan game | [![Stars](https://img.shields.io/github/stars/brixtonpham/brixtonpham?style=flat-square&color=111827)](https://github.com/brixtonpham/brixtonpham) |

**Additional NAPI-RS / PyO3 parser & security prototypes (13 repos):**
[sanitize-html-rs](https://github.com/brixtonpham/sanitize-html-rs) · [marked-rs](https://github.com/brixtonpham/marked-rs) · [fast-xml-parser-rs](https://github.com/brixtonpham/fast-xml-parser-rs) · [jsdiff-rs](https://github.com/brixtonpham/jsdiff-rs) · [qs-rs](https://github.com/brixtonpham/qs-rs) · [js-yaml-rs](https://github.com/brixtonpham/js-yaml-rs) · [cron-parser-rs](https://github.com/brixtonpham/cron-parser-rs) · [jsonrepair-rs](https://github.com/brixtonpham/jsonrepair-rs) · [email-validator-rs](https://github.com/brixtonpham/email-validator-rs) · [markdown-it-rs](https://github.com/brixtonpham/markdown-it-rs) · [wcmatch-rs](https://github.com/brixtonpham/wcmatch-rs) · [mistune-rs](https://github.com/brixtonpham/mistune-rs) · [langchain-text-splitters-rs](https://github.com/brixtonpham/langchain-text-splitters-rs)

**Upstream forks (63 repos):** [OpenSandbox](https://github.com/brixtonpham/OpenSandbox), [sqlfluff](https://github.com/brixtonpham/sqlfluff), [microsandbox](https://github.com/brixtonpham/microsandbox), [smolvm](https://github.com/brixtonpham/smolvm), [maturin](https://github.com/brixtonpham/maturin), [fallow](https://github.com/brixtonpham/fallow), [agentic_security](https://github.com/brixtonpham/agentic_security), [rust-anything](https://github.com/brixtonpham/rust-anything), [safe-anything](https://github.com/brixtonpham/safe-anything), [mobile-agent-testers](https://github.com/brixtonpham/mobile-agent-testers), and more.

</details>

---

<details>
<summary>🎮 <strong>Ô ăn quan</strong> — Play a live turn via GitHub Issues</summary>

<!-- OANQUAN:START -->
<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/brixtonpham/brixtonpham/game-state/board-dark.svg?v=g1-t1" />
  <img alt="Ô ăn quan board — Game 1, Turn 1 (North to move)" src="https://raw.githubusercontent.com/brixtonpham/brixtonpham/game-state/board-light.svg?v=g1-t1" />
</picture>

**North's turn (top row)** — click a pit & direction, then press **Create** on the prefilled issue:

| N1 (6) | N2 (6) | N3 (0) | N4 (6) | N5 (6) |
| :---: | :---: | :---: | :---: | :---: |
| [←](https://github.com/brixtonpham/brixtonpham/issues/new?title=oanquan%7Cg1%7Ct1%7CN1%7CL&body=Click%20Create%20to%20sow%20N1%20left.%20No%20edit%20needed.) · [→](https://github.com/brixtonpham/brixtonpham/issues/new?title=oanquan%7Cg1%7Ct1%7CN1%7CR&body=Click%20Create%20to%20sow%20N1%20right.%20No%20edit%20needed.) | [←](https://github.com/brixtonpham/brixtonpham/issues/new?title=oanquan%7Cg1%7Ct1%7CN2%7CL&body=Click%20Create%20to%20sow%20N2%20left.%20No%20edit%20needed.) · [→](https://github.com/brixtonpham/brixtonpham/issues/new?title=oanquan%7Cg1%7Ct1%7CN2%7CR&body=Click%20Create%20to%20sow%20N2%20right.%20No%20edit%20needed.) | *empty* | [←](https://github.com/brixtonpham/brixtonpham/issues/new?title=oanquan%7Cg1%7Ct1%7CN4%7CL&body=Click%20Create%20to%20sow%20N4%20left.%20No%20edit%20needed.) · [→](https://github.com/brixtonpham/brixtonpham/issues/new?title=oanquan%7Cg1%7Ct1%7CN4%7CR&body=Click%20Create%20to%20sow%20N4%20right.%20No%20edit%20needed.) | [←](https://github.com/brixtonpham/brixtonpham/issues/new?title=oanquan%7Cg1%7Ct1%7CN5%7CL&body=Click%20Create%20to%20sow%20N5%20left.%20No%20edit%20needed.) · [→](https://github.com/brixtonpham/brixtonpham/issues/new?title=oanquan%7Cg1%7Ct1%7CN5%7CR&body=Click%20Create%20to%20sow%20N5%20right.%20No%20edit%20needed.) |

</div>

<details>
<summary>How to play (3 lines) · Recent moves · Top players</summary>

1. Pick one of the active side's 5 pits (`←` left or `→` right) to drop 1 stone per pit around the ring.
2. Land before a non-empty *dân* pit to keep sowing; land before an empty pit followed by a full pit to **capture** it (chain captures allowed; non-empty **Quan** stops sowing).
3. Game ends when both big **Quan** bowls (10 pts each) are empty. Remaining *dân* go to their owner's side; highest score wins.

**Last 5 moves**

| Turn | Player | Side | Move | Captured |
| ---: | :--- | :--- | :---: | ---: |
| 1 | [@brixtonpham](https://github.com/brixtonpham) | South | `S3 →` | +6 |

**Top players**

| Player | Moves | Captured | Wins |
| :--- | ---: | ---: | ---: |
| [@brixtonpham](https://github.com/brixtonpham) | 1 | 6 | 0 |

</details>
<!-- OANQUAN:END -->

</details>

<div align="center">
  <sub><em>OSS activity auto-synced daily via GitHub Actions</em></sub>
</div>
