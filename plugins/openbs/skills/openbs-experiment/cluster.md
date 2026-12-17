# Running a controlled study on shared compute

Use the site's current scheduler, account and quota information. The [Della](https://github.com/zlab-princeton-internal/cluster-guide/tree/main/della), [Neuronic](https://github.com/zlab-princeton-internal/cluster-guide/tree/main/neuronic) and [TPU](https://github.com/zlab-princeton-internal/cluster-guide/tree/main/tpu) guides illustrate distinct operating environments. Check network access, filesystem visibility, purge policy and permitted setup nodes separately at each site.

## Budget and recovery

- Record `claim / run / attempt / git SHA and local diff / environment / input version / seed / command / hardware / job ID / raw logs / checkpoint / metric row`. Keep secrets out of records. A task ID identifies a logical run. A retry gets a separate attempt log.
- Pilot at small scale. For example, 2 variants × 3 seeds × 4 GPUs × 0.5 h = 12 GPU-hours. A single extra attempt at that size adds 2 GPU-hours. State the total cap, wall-time and failed-attempt assumptions. Check combinations of compute, storage, requests and egress against actual quotas and rates.
- Stage inputs once, validate checksums and reserve persistent space for final outputs. Treat local scratch as disposable. Checkpoint enough state to restore the model, optimizer, step, random streams and data cursor where applicable. Test a restart on a small run and check for duplicate evaluation rows. Keep the last good checkpoint until its replacement verifies.

## GPU / Slurm

Use a compute allocation for workloads. Stage dependencies on a permitted networked node for offline compute nodes. A small GPU partition can validate the harness but a sliced GPU may change the performance comparison. Match ranks to GPUs. Avoid multiplying one launcher per GPU by another full set of local ranks.

Illustrative single-GPU batch file. Replace site-specific fields and the command using the actual project. Ensure the log destination exists before submission.

```bash
#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=00:10:00
#SBATCH --output=pilot-%j.log
set -euo pipefail
srun ./run-pilot.sh
```

For pending jobs inspect `squeue -j JOB_ID` and the reason (resources, policy, dependency, priority). For a failed run inspect `sacct -j JOB_ID --format=JobID,State,ExitCode,Elapsed,MaxRSS`, rank logs, device memory and site utilization tools such as `jobstats` where available. Distinguish host OOM, device OOM, timeout and data starvation. Before scaling, size CPU, RAM, GPU and time from observations.

## TPU / Jobman

Confirm framework support, accelerator topology, project, region/zone, quota and pricing class. Keep data close to workers. Estimate storage operations for many small objects and use sharded inputs when appropriate. Validate worker count, rendezvous, identical setup and a single writer for shared metrics. Separate compilation time from steady-state performance and report both when startup matters.

Use a fixed job for debugging one command. For a sweep or preemptible workers, separate the persistent controller, worker setup and logical tasks. Use the site's [Jobman guide](https://github.com/zlab-princeton-internal/jobman/blob/main/GET_STARTED.md) and installed CLI. A controller running in tmux still depends on its host. Record the actual revision on workers even when using a named branch.

Illustrative fragment of a queue file. Supply a real repo, environment, zone, accelerator and commands before use. Match the worker's `job.queue.config` to the file and enable queue mode.

```yaml
repos:
  study: https://example.org/replace-with-repo.git
defaults:
  repo: study
  branch: main
  env: study
  zone: us-central1-b
  max_jobs: 1
  max_retries: 2
accelerators:
  v6e-64:
    tasks:
      - id: C1-base-s7
        workers: all
        run: bash train.sh --seed 7
      - id: C1-eval-s7
        depends_on: C1-base-s7
        workers: [0]
        run: bash eval.sh --seed 7
```

- Inspect `jobman list`, `jobman queue tasks.yaml --show-all` and `jobman queue tasks.yaml --task C1-base-s7`. Check exact zone and accelerator match, dependency history and concurrency. Give independent seeds separate IDs and output paths. Never count simultaneous replicas of a single task as independent trials.
- Inspect per-attempt metadata and worker logs under `jobs/tasks/`. In the [reviewed queue implementation](https://github.com/zlab-princeton-internal/jobman/blob/785e8f42e18b1993ea3c5992caa8a51d539b05b3/jobman/queue.py), a task can be marked `done` after exhausting retries. Inspect final history, output integrity and metrics before accepting a result. Interruptions can recur outside the failure limit, so enforce a separate elapsed-time or spending cap.
- Diagnose repeated failures before retrying. Verify worker liveness and checkpoint ownership before suggesting a targeted requeue. Do not hand-edit generated queue state. Confirm allocation, queued requests, persistent disks and storage independently after teardown. Mark unverified resources and identify the owner responsible for releasing them.
