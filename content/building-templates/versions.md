---
id: versions
title: Versions: publishing and installing
order: 4
group: Making a change
summary: >
  A change reaches a Routine in two steps: publishing mints an immutable
  Version of a Routine Template on its Copy, and installing brings each
  Routine on the Copy to it, the one published from at once and the rest on
  their Daily Update. `app publish` starts both, and `app apply` retries a
  blocked Install. A Run keeps its Version, so a Routine upgraded mid-run
  never mixes code.
lede: >
  How a change to a template reaches its Routines: publishing creates a
  Version, and installing brings each Routine up to it.
concepts: [copying-a-template, app-bundle, manifest-keys]
---

A Routine runs one Version of its template at a time. A change to the
template reaches it in two steps that are easy to conflate: a **Publish**
makes a new Version on the Workspace's Copy of the template (see
[copying a template](https://docs.popcorn.ai/copying-a-template.md)),
and an **Install** brings one Routine onto it. A Version can exist while no
Routine runs it, and that gap is where most confusion about "did my change
go out" lives.

This guide publishes a Version of the `offsite` Copy of the
[Questionnaire](https://docs.popcorn.ai/questionnaire-template.md)
template, which `#team-offsite` runs, adding a `Team`
[Column](https://docs.popcorn.ai/table-columns.md) to its `recipients`
[Table](https://docs.popcorn.ai/tables.md). Publishing takes the
[Popcorn CLI](https://docs.popcorn.ai/cli.md), which you can run yourself or
have an agent with a terminal run. Your agent can also read the files and
check the Install for you, and those steps have a prompt you might give it.

## Read the files

> "Show me the Manifest of #team-offsite's template."

> [!TIP] MCP tool call
> Your assistant calls `list_routine_files`, then `read_routine_file` for
> `manifest.yaml`.

The listing's header names the Copy and the Version edits are based on,
the Copy's Head.

To edit them, check the Head out to disk:

```bash
popcorn app checkout --channel '#team-offsite'
```

The files go into `./questionnaire`, named after the template. If that
directory already has files, the command asks before it overwrites them;
`--dir` names another one.

## Make the change

Add the Column to `recipients`, after `Name`:

```yaml title="manifest.yaml"
      - name: Name
        type: string
        pii: true
      - name: Team
        type: string
```

A Column is added at Install and never dropped, so a later rename leaves
this one behind with its data: see
[Manifest keys](https://docs.popcorn.ai/manifest-keys.md). Nothing in
Questionnaire writes `Team`; people and the Routine's
[Agent](https://docs.popcorn.ai/agent.md) fill it in.

Every Version also needs a higher `version:`, edited in the same change.
The Copy's series is its own, so `offsite` goes from `0.3.0` to whatever
you choose, such as `0.4.0`.

## Publish it

Check the change, then publish it:

```bash
popcorn app validate ./questionnaire
popcorn app publish ./questionnaire -m "Add a Team column to recipients"
```

`app validate` checks the files offline, then sends the edits to the server,
which runs the checks a Publish makes and publishes nothing. `app publish`
asks before it sends anything, naming the Copy. Once the Version exists it
lists the files that changed and says how many other Routines on `offsite`
will update, if any. `-m` is the note recorded on the Version. An agent
running it adds
[`--yes`](https://docs.popcorn.ai/template-authoring.md#publish-a-version).

> [!WARNING] A Publish reaches every Routine on the Copy
> `#team-offsite` installs `0.4.0` at once, and every other Routine on
> `offsite` takes it on its next Daily Update.

## Check that it landed

> "Is #team-offsite on the new version yet?"

> [!TIP] MCP tool call
> Your agent calls `get_routine`.

`get_routine`'s **Version** line says what the Routine runs and its
**Install** line whether the last Install landed; `popcorn app status
./questionnaire` says the same. If it shows the Install failed or was
blocked, `popcorn app apply ./questionnaire` retries it: see
[Installing](#installing).

## Publishing

A Publish mints the next Version on a Copy and starts an Install on the
Routine it names. It is an operation on the Copy, not on one Routine: every
other Routine on the Copy takes the new Version on its own Daily Update. It
needs a Workspace admin.

`popcorn app publish` asks before it publishes, naming the Copy rather than
a count: the reach, how many other Routines on the Copy will update, is
reported only once the Version exists. `popcorn app validate` runs the same
checks on the files beforehand and publishes nothing; it doesn't check that
you are a Workspace admin.

A Publish is based on the Copy's newest Version, its **Head**. A Publish
whose base is not the Head is refused, unless the files it would publish
are identical to the Head's, which is how a retried Publish succeeds; a diff
computed against an older Version would drop whatever the Versions in
between changed. A
Routine's own Version lags the Head while an Install has not landed, and
for good on a Routine that takes no updates; that is why
`popcorn app checkout` and `list_routine_files` read the Head of a Copy by
default. If someone else publishes to the Copy after your Checkout, check
out again and redo the edits.

### What a Publish refuses

A Publish is refused when:

- the caller is not a Workspace admin
- the request carries no file changes and no deletions
- the base is not a Copy the Workspace can see, or is no longer its Head
  and the files it would publish differ from the Head's
- the named Routine runs a different Copy, or Popcorn's version
- the tree has a path outside the Bundle shape, two files under `prompts/` or
  `templates/` that would install under the same key (`prompts/x.md` and
  `prompts/x.txt`), or a root YAML file whose top level is not a mapping
- a Flow does not parse strictly — a misspelled key, a `call_flow` naming its
  own Flow or one the Bundle does not have, or a `foreach` asking for more
  `max_parallel` than the platform allows
- a Flow is one every Run would refuse, such as one that refers to a Step
  that isn't there
- the Manifest has no `version:`, a Version that does not advance, or no
  `app_type:` or a different one from its Copy's
- a Flow name is not a slug, or a Flow declares its own `trigger:`
- a `tables:` entry would be refused by the store at Install — an unknown
  `type` or `display` kind, a `format` that does not suit its type, a merge
  setting without the policy it belongs to, and the other Column rules in
  [adding a Table](https://docs.popcorn.ai/adding-a-table.md). The
  refusal names each Table and Column
- a Transition's `writes` holds a value the store would refuse for its
  Column, such as `''` into a datetime Column (write `null` instead);
  staff `cta:` buttons have no `cta_apply` Flow to run; or a
  `status_kinds:` kind would be refused by every Install.
  `popcorn app validate` names each finding by its rule: `transition_write_type`,
  `cta_apply_missing` and `status_kind_invalid`
- the Version or its content already exists (below)

### What a Publish lets through

A Publish accepts a Version with any of these problems. Some have a command
that finds them:

| Problem | What finds it |
|---|---|
| a graph with a Review and no Step marker, so the Routine lists no Steps; see [the Publish checks](https://docs.popcorn.ai/states-authoring.md#checks-once-the-graph-parses) | nothing |
| a Flow reading `$channel.integrations.<name>` that neither the Manifest nor any Flow declares; see [Flow grammar](https://docs.popcorn.ai/flow-grammar.md) | `popcorn app validate`, as an `undeclared-integration` warning |
| a `documents:` entry whose `accept` differs from its Flow's `foundation.file.detect` | nothing |
| a `feature.onboarding.evaluate` Step whose `required_steps` differs from the setup checklist's required steps; see [the setup checklist](https://docs.popcorn.ai/setup-checklist.md#how-the-routine-is-marked-set-up) | nothing |
| a Flow that refers to a key its Activity doesn't return | `popcorn flow validate` |
| a `$channel.*` reference the Routine can't satisfy: a parameter (a Routine Setting) that is not set, a declared Integration that is not connected, or a Connection whose provider contradicts the declaration; each fails a Run | `popcorn channel-config show --strict`, for the Version the Routine runs, so once the Install has landed |

Every check here asks *is this allowed and well-formed*. None asks
**did you mean to do this to every Routine on the Copy**, and none refuses a
Publish for its reach.

### A Version never changes

A Version is identified two ways: by its **semver on its Copy**, the
Manifest's `version:`, which you choose, and by a **digest** of its files,
which you do not. Popcorn's version and each Copy are separate series, so two
Copies can each hold a `1.0.1`. The number the CLI and MCP print as a
Version's id (`version: 913`) is a third handle, assigned by Popcorn. A
Publish has four outcomes:

| What you send | What happens |
|---|---|
| a new semver, new content | published |
| the same semver, byte-identical content | no-op, reported as such |
| the same semver, different content | refused — Versions are immutable |
| a new semver, content identical to an earlier Version on the Copy | refused — the digest is taken |

A new semver must also be higher than the Copy's newest, which the server
enforces.

So a mistake is corrected by publishing forward, never by editing, and
nothing moves a Routine back to an earlier Version. An old Version cannot be
republished byte for byte, because its digest is taken: bump the Version and
change something — the Manifest's `changelog:` saying why is the honest
change. An old Version can be read back, by its id or its semver, with
`list_routine_files` and `read_routine_file`'s `version`. Version ids are
the numbers a Publish and `list_routine_files` print; nothing lists a
Copy's past Versions. To make old content current again, take a
fresh read of the Head, put the old files over it — deleting any file the old
Version lacked — and publish forward with a bump.

## Installing

An Install brings one Routine to one Version: it reconciles its Tables,
Scalars, Schedules, Webhooks and configuration (the *channel config*, which
holds its parameters and Connections), and moves the Routine onto the Version
last. Installs follow creating a Routine from a template, a Publish, a retry
and each Daily Update.

**The Daily Update** installs the Head of each Routine's Copy once a day,
which is how a Publish reaches the Routines you did not publish from, and how
a Routine on Popcorn's version reaches the newest Version its Workspace's
Release Track offers. It runs as the Workspace, not as the person who
published. It never moves a Routine onto a Copy, and it skips archived
Routines, Routines locked against template updates, and Routines with no
update schedule.

An Install can be blocked — another Install may be in progress, or the
Routine locked against template updates — and that is reported separately
from whether the Publish succeeded, because the Version publishes either way.
An Install reported as started has not necessarily landed either: it
re-checks when it runs, and can still skip. `get_routine`'s **Install**
line shows what the Routine actually runs: whether an Install is running,
retrying, failed, skipped or locked, with a failed Install's error, a
skipped one's reason, and the next step that moves the Routine on.

**`popcorn app apply` is the retry.** It brings one Routine on a Copy up to
the Copy's Head, takes no Version from you — there is no argument through
which one Routine's content reaches another — and says there is nothing to do
when the Routine already runs the Head. It works from the server's state
alone, so `popcorn app apply --channel '#team-offsite'` works without the
Checkout that published, which re-running the Publish cannot do. On a locked
Routine it is refused rather than queued. It needs a Routine Role of
`member` or above, or a Workspace admin.

> [!CAUTION] Not on a Routine still on Popcorn's version
> Such a Routine takes new Versions through its Daily Update, not through a
> retry. In a Workspace that owns exactly one Copy of its template,
> `popcorn app apply` moves it onto that Copy instead, without asking, and a
> Copy can't be undone; with two or more it is refused as ambiguous. See
> [copying a template](https://docs.popcorn.ai/copying-a-template.md).

## A Run keeps the Version it started on

When a Flow starts, it reads the Version its Routine runs once and records
it for that Run. Everything the Run needs — the Flow, any code block it
calls, the Routine's parameters and Connections — is then read from *that*
Version, and nothing is looked up through the Routine again. A Flow started
with `call_flow` inherits its parent's Version.

- **An Install mid-run does not affect the Run.** The old Flow keeps pairing
  with the old code until it ends. A Flow and the code it calls are
  published, versioned and installed together, and never mix.
- **A replay reads the same Version.** The Version is recorded in the Run's
  history, so re-executing an old Run cannot pick up newer files.
- **Data is not pinned.** Table Rows and Scalars are read live, so a Run that
  outlives an Install sees Rows the new Version wrote. The parameters and
  Connections behind `$channel.*` are pinned with the Run, so a parameter
  edited mid-run is seen only by later Runs. So is a Routine's installed
  [Recipe](https://docs.popcorn.ai/state-machine.md): a Run
  already going keeps judging Rows by the graph it started with.
- **Only `call_flow` inherits the Version.** `foundation.workflow.start_flow`
  starts a separate Run, which reads the Routine's Version when it starts: if
  an Install lands in between, a parent on Version *n* can launch a child on
  *n+1*. An App Agent's Flow tools are pinned to the Version of the turn that
  called them.

## More on the commands

`app validate` checks offline, before anything is sent, that `version:` is
higher than the checked-out Version's, and reports `clears-app-type` as an
error on a Manifest that has lost `app_type:`. Its server checks need you to
be logged in, with edits since the Checkout; otherwise it prints `server
checks: skipped` with the reason.

Instead of editing `version:` yourself, `popcorn app publish --bump minor`
writes `version: "0.4.0"` into `manifest.yaml` once the Version exists; it is
refused on a Manifest that already advances past the Head, and
`app validate` reports the unbumped `version:` as an error, so use one or
the other.

`popcorn app checkout --version <id>` checks an earlier Version out
read-only, and publishing from that Checkout is refused.

`popcorn app status` prints the Version id and says what the Routine runs
and whether an Install is running, retrying, failed, skipped or locked,
ending with a `Next:` line where something moves it on. In
`popcorn app apply --json`, a Routine that already runs the Head says
`already_current`.
