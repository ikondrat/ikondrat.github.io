# 6-Week Roadmap: Staff+ Developer Productivity (Anthropic)

**Goal:** close the gaps in the "strong candidates may have" list with one public, demoable artifact — a polyglot monorepo with Bazel, remote caching, Nix, CI orchestration, a merge queue, and a developer CLI. ~10 hrs/week.

**The artifact:** a GitHub repo (suggested name: `polyrepo-lab` or `devx-monorepo`) containing Go + Rust + Python services sharing libraries, built and tested entirely through Bazel, with reproducible environments and real CI. Every week adds a layer. The README documents measured results (build times, cache hit rates) — those numbers become your interview stories.

---

## Week 1 — Monorepo + Bazel fundamentals

**Build:**
- Create the repo: 2 small services (Go API, Rust CLI) + 1 Python tool, with a shared proto/library used by all three.
- Set up Bazel with **bzlmod** (`MODULE.bazel`), `rules_go`, `rules_rust`, `rules_python`.
- Get `bazel build //...` and `bazel test //...` green. Add `gazelle` for BUILD file generation (Go).

**Learn:** Bazel concepts — targets, visibility, hermeticity, action graph, query language (`bazel query`, `bazel cquery`).

**Read:** *Software Engineering at Google* (free online) — chapters on Build Systems & Build Philosophy, and Large-Scale Changes.

**Interview story unlocked:** "why monorepos + hermetic builds" from first principles.

## Week 2 — Reproducibility: Nix + container images

**Build:**
- Add a **Nix flake** providing the dev shell: pinned Go/Rust/Python toolchains, Bazel itself, linters. `nix develop` = identical environment on any machine.
- Build OCI images for each service via **rules_oci** (no Dockerfiles — images from Bazel, deterministic layers).
- Bonus: build one image with `nix dockerTools` and compare approaches in the README.

**Learn:** Nix language basics, flakes, why content-addressed stores beat `apt-get` in CI; image layering and reproducible image digests.

**Interview story unlocked:** "Nix/Docker and managing large image/package sets" — you can now compare Dockerfile vs rules_oci vs Nix images with hands-on evidence.

## Week 3 — CI orchestration

**Build:**
- **Buildkite** (free for individuals): self-hosted agent (your machine or a cheap VM), pipeline running `bazel build/test //...`.
- Add **affected-target detection**: compute changed targets vs the merge base (`bazel query` + target diffing, e.g. `bazel-diff`) so CI only tests what changed. Measure the speedup.
- Mirror a minimal pipeline in **GitHub Actions**; write a short comparison (orchestration model, agent control, scaling) in the README.

**Learn:** CI at scale — agent fleets, pipeline-as-code, retry/flake handling, artifact handling.

**Interview story unlocked:** direct Buildkite experience (named in the job spec) plus a defensible opinion on Buildkite vs GHA.

## Week 4 — Remote caching + remote execution

**Build:**
- Stand up a **remote cache**: start with `bazel-remote` self-hosted, then connect **BuildBuddy** (free tier, implements the Bazel Remote Execution API).
- Enable remote execution on BuildBuddy; observe builds executing remotely.
- Measure and document: cold build vs warm-cache build vs remote-exec build. Put a table in the README.

**Learn:** Remote Execution API concepts — action digests, CAS, executors; what breaks hermeticity and poisons caches.

**Interview story unlocked:** "remote build execution systems (Bazel RE API, BuildBuddy)" — verbatim from the job spec.

## Week 5 — Merge queue + GitHub automation + dev CLI

**Build:**
- Enable **GitHub merge queue** on the repo with required Buildkite/GHA checks; document how it prevents semantic merge conflicts.
- Write a small **GitHub automation bot** (Go or Rust, GitHub API): e.g. auto-label PRs by affected Bazel targets, comment with build stats, or enforce review rules.
- Write a **developer CLI** (`devx`): one entry point wrapping common workflows — `devx test-affected`, `devx new-service <lang>` (scaffolds BUILD files), `devx env-check`.

**Learn:** merge queue semantics at scale (batching, speculative builds), GitHub Apps vs PAT auth, webhooks.

**Interview story unlocked:** "CLI tools, developer-facing services, and GitHub API automation" — the last bullet of the spec.

## Week 6 — Polish, metrics, interview prep

**Build:**
- README as a design doc: architecture diagram, the measured numbers from weeks 3–4, trade-offs you'd make differently at 1000-engineer scale.
- Optional but high-value: a short blog post ("Adding remote build execution to a polyglot monorepo") — Anthropic explicitly values communication.

**Prep:**
- System design drills: design CI for a monorepo with 1000s of daily builds; design a merge queue; design a flaky-test quarantine system. Practice out loud.
- Map every job-spec bullet to a story: Lightly/Crowdhouse CI+Docker ownership for the real-world scale, this repo for the named tech.
- Behavioural: Yandex (leading teams, standards at scale), Crowdhouse (EM + incident response) for the Staff+ "working through others" angle.

---

## Budget & infra
Everything fits free tiers: Buildkite (free for personal), BuildBuddy (free tier), GitHub (free), Nix (free). A small VM for the Buildkite agent (~$5–10/mo) is the only likely cost.

## Honest framing for the application
You don't need to finish all 6 weeks before applying — applications are rolling, but interviews take weeks to schedule. A reasonable play: apply after Week 2–3, keep building during the pipeline. The CV can then truthfully say "currently building a public polyglot monorepo with Bazel remote execution, Nix, and Buildkite" with a link.

## Weekly definition of done
- [ ] W1: `bazel test //...` green across 3 languages
- [ ] W2: `nix develop` + Bazel-built OCI images
- [ ] W3: Buildkite pipeline + affected-target CI, speedup measured
- [ ] W4: BuildBuddy remote exec working, build-time table in README
- [ ] W5: merge queue on, bot + `devx` CLI shipped
- [ ] W6: README design doc + interview drills done
