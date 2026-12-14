/**
 * Checks `npm run scoreboard` on made-up sample data in a temporary folder (nothing is written to data/metrics):
 * no snapshots, one snapshot, a test that should be kept, one that should be dropped and one that should be extended.
 *
 *   npm run scoreboard:test
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const root = fs.mkdtempSync(path.join(os.tmpdir(), 'fs101-scoreboard-'));
const DAY = 86_400_000;
const day1 = Date.parse('2026-11-08T00:00:00Z'); // story 20
const tsOf = (story: number) => day1 + (story - 20) * DAY;
const failures: string[] = [];

type Plan = { igLikes: (s: number) => number; fbLikes: (s: number) => number; thLikes: (s: number) => number; igShares: (s: number) => number; skip: (s: number) => number; thReposts?: (s: number) => number; fbNoTs?: number };

function writeStories(dir: string) {
  fs.mkdirSync(dir, { recursive: true });
  const put = (n: number, extra: string) => fs.writeFileSync(path.join(dir, `${String(n).padStart(3, '0')}-x.mdx`), `---\nnumber: ${n}\n${extra}\n---\nbody\n`);
  for (let n = 20; n <= 45; n++) put(n, n === 35 ? 'format: quiz' : n === 37 ? 'series: "On this day"' : 'series: null');
}

function writeSnapshots(dir: string, plan: Plan, from: string, to: string) {
  fs.mkdirSync(dir, { recursive: true });
  for (let t = Date.parse(`${from}T05:00:00Z`); t <= Date.parse(`${to}T05:00:00Z`); t += DAY) {
    const stories = [];
    for (let s = 20; s <= 45; s++) if (tsOf(s) <= t && t - tsOf(s) < 15 * DAY) stories.push(s);
    const ig = stories.map((s) => ({
      id: `ig${s}`, story: s, timestamp: new Date(tsOf(s)).toISOString().replace('.000Z', '+0000'), likes: plan.igLikes(s), comments: 0, shares: plan.igShares(s), saves: 0, reposts: null,
      reach: 100, views: 120, follows: null, avg_watch_ms: 6000, total_watch_ms: 1, skip_rate: plan.skip(s),
    }));
    const fb: any[] = stories.map((s) => ({ id: s === plan.fbNoTs ? `777${s}` : `fb${s}`, story: s, timestamp: s === plan.fbNoTs ? null : new Date(tsOf(s)).toISOString(), likes: plan.fbLikes(s), comments: 0, shares: 0, saves: null, reposts: null, reach: null, views: 50, views_incl_replays: 60, avg_watch_s: 5, skip_rate: null }));
    // A posted-directly Reel (no Meta timestamp) leaves its deleted old cut in the list as an empty row with a timestamp.
    if (plan.fbNoTs !== undefined && stories.includes(plan.fbNoTs)) fb.push({ id: `fbold${plan.fbNoTs}`, story: plan.fbNoTs, timestamp: new Date(tsOf(plan.fbNoTs)).toISOString(), likes: null, comments: null, shares: null, saves: null, reposts: null, reach: null, views: null, views_incl_replays: null, avg_watch_s: null, skip_rate: null });
    const th = stories.map((s) => ({ id: `th${s}`, story: s, timestamp: new Date(tsOf(s)).toISOString(), likes: plan.thLikes(s), comments: 0, shares: 0, saves: null, reposts: plan.thReposts?.(s) ?? 0, reach: null, views: 20, avg_watch_s: null, skip_rate: null }));
    const date = new Date(t).toISOString().slice(0, 10);
    fs.writeFileSync(
      path.join(dir, `${date}.json`),
      JSON.stringify({ schema: 1, read_at: new Date(t).toISOString(), facebook: { followers: 1, page_likes: 1, reels: fb, posts: [] }, instagram: { followers: 0, posts: ig }, threads: { followers: 0, posts: th } }),
    );
  }
}

const experiments = {
  entries: [
    { id: 'baseline', kind: 'baseline', name: 'Trial baseline', status: 'planned', start: '2026-11-08', end: '2026-11-17', change: 'trial', counted: { stories: { from: 20, to: 28 }, rule: 'stories 20-28' }, scoreAt: { mode: 'latest', notAfter: '2026-11-18' }, excludeStories: '900-908' },
    {
      id: 'test-1', kind: 'test', name: 'Test 1', status: 'planned', start: '2026-11-23', end: '2026-11-29', change: 'feeling', counted: { stories: { from: 35, to: 41 }, rule: 'stories 35-41' }, excludeStories: '900-908',
      compare: { previous: { stories: { from: 28, to: 34 }, label: 'the week before' } },
      bar: { likesPerPost: { pctAbove: 30, against: 'baseline' }, shares: { minShares: 3, minPosts: 2, ratesAbove: 'baseline' } },
    },
    // A bar written as text (like the share test of 19-28 Nov): nothing in it can be scored, so it must never read as cleared.
    {
      id: 'text-bar', kind: 'test', name: 'Text bar test', status: 'ended', start: '2026-11-23', end: '2026-11-29', change: 'text bar', counted: { stories: { from: 35, to: 41 }, rule: 'stories 35-41' }, excludeStories: '900-908',
      bar: { main: 'shares per 1,000 reached above the trial', guardrails: 'skip at or below the trial' },
    },
    // Counted and compared stories given as explicit lists (since 2 Dec the daily numbers are not consecutive).
    {
      id: 'list-set', kind: 'test', name: 'List test', status: 'planned', start: '2026-11-23', end: '2026-11-29', change: 'list', counted: { stories: { list: [35, 37, 41] }, rule: 'stories 35, 37, 41' }, excludeStories: '900-908',
      compare: { previous: { stories: { list: [28, 30, 32] }, label: 'three earlier' } },
      // An out-of-reach bar, so this entry never prints KEEP and the other runs' KEEP counts stay as they were.
      bar: { likesPerPost: { pctAbove: 1000, against: 'previous' } },
    },
  ],
};
const expFile = path.join(root, 'experiments.json');
fs.writeFileSync(expFile, JSON.stringify(experiments));
const stories = path.join(root, 'stories');
writeStories(stories);

// Our own posting record (stands in for data/sent.json): story 36's Facebook Reel was posted directly, so only this record has its time.
const sentFile = path.join(root, 'sent.json');
fs.writeFileSync(sentFile, JSON.stringify({ sent: [], social: [{ number: 36, network: 'facebook', status: 'posted', at: new Date(tsOf(36)).toISOString(), detail: 'posted reel 77736 (music: x)' }] }));

function run(name: string, metrics: string, now: string, expect: string[], reject: string[] = []) {
  const text = execFileSync('npx', ['tsx', 'scripts/scoreboard.ts', '--metrics', metrics, '--experiments', expFile, '--stories', stories, '--sent', sentFile, '--now', now], { encoding: 'utf8' });
  for (const e of expect) if (!text.includes(e)) failures.push(`${name}: expected "${e}"`);
  for (const r of reject) if (text.includes(r)) failures.push(`${name}: did not expect "${r}"`);
  if (process.env.SHOW) console.log(`\n===== ${name} =====\n${text}`);
  return text;
}

// 1. No snapshots at all (the folder does not even exist).
run('no snapshots', path.join(root, 'none'), '2026-11-30T00:00:00Z', ['Snapshots in', ': 0.', 'Not enough data', 'NOT ENOUGH DATA (no snapshots)']);

// 2. One snapshot only: the test posts are not yet 48 h old.
const one = path.join(root, 'one');
writeSnapshots(one, { igLikes: () => 2, fbLikes: () => 0, thLikes: () => 0, igShares: () => 0, skip: () => 55 }, '2026-11-10', '2026-11-10');
run('one snapshot', one, '2026-11-30T00:00:00Z', ['Snapshots in', ': 1.', 'NOT ENOUGH DATA', 'not posted yet'], ['no 48 h score yet for stories 035']);

// 3. A test that clears its bar: more likes, 3 shares from 2 posts, skip rate down.
const keep = path.join(root, 'keep');
writeSnapshots(keep, { igLikes: (s) => (s >= 35 && s <= 41 ? 4 : 2), fbLikes: (s) => (s >= 35 && s <= 41 ? 1 : 0), thLikes: (s) => (s >= 35 && s <= 41 ? 1 : 0), igShares: (s) => (s === 36 ? 2 : s === 38 ? 1 : 0), skip: (s) => (s >= 35 && s <= 41 ? 50 : 55) }, '2026-11-10', '2026-12-03');
const keepText = run('keep', keep, '2026-12-02T05:00:00Z', ['Verdict', 'KEEP: the bar is cleared and the early signs agree', 'likes per post: PASS', 'shares: PASS', '3 shares from 2 different stories', 'quiz', 'comparison', 'No missing days'], ['MISSING DAYS']);
if (!keepText.includes('NO MACHINE VERDICT: this bar is written as text')) failures.push('text bar: expected NO MACHINE VERDICT for a bar written as text');
if ((keepText.match(/KEEP: the bar is cleared/g) ?? []).length !== 1) failures.push('text bar: a bar written as text must never print KEEP (found 7 Dec 2026 on the share test)');
if (!/Stories scored \| 7 \| 9 \| 7/.test(keepText)) failures.push('keep: expected 7 test stories, 9 baseline stories and 7 previous-week stories scored');
if (!keepText.includes('Scored: 9 posts (3 of 3 counted stories)')) failures.push('story list: expected the list entry to count exactly stories 35, 37 and 41 (9 posts on 3 networks)');
if (!/Stories scored \| 3 \| 9 \| 3/.test(keepText)) failures.push('story list: expected 3 test stories, 9 baseline and 3 listed previous stories scored');

// 4. A test that misses on likes and shares: dropped.
const drop = path.join(root, 'drop');
writeSnapshots(drop, { igLikes: (s) => (s >= 35 && s <= 41 ? 1 : 2), fbLikes: () => 0, thLikes: () => 0, igShares: () => 0, skip: () => 55 }, '2026-11-10', '2026-12-03');
run('drop', drop, '2026-12-02T05:00:00Z', ['DROP: misses on every part of the bar', 'likes per post: FAIL', 'shares: FAIL']);

// 5. Likes clear the bar but there are only 2 shares: extended once, not kept.
const extend = path.join(root, 'extend');
writeSnapshots(extend, { igLikes: (s) => (s >= 35 && s <= 41 ? 4 : 2), fbLikes: () => 0, thLikes: () => 0, igShares: (s) => (s === 36 ? 2 : 0), skip: () => 55 }, '2026-11-10', '2026-12-03');
run('extend', extend, '2026-12-02T05:00:00Z', ['EXTEND one more week', 'likes per post: PASS', 'shares: FAIL']);

// 7. One 30-like post among six with none, against a baseline of 2: it clears the likes bar on the mean, but one post
//    cannot decide a test (the median is 0), so the verdict is EXTEND and the post is listed. Shares are real (3 from 2 stories).
const outlier = path.join(root, 'outlier');
writeSnapshots(outlier, { igLikes: (s) => (s === 36 ? 30 : s >= 35 && s <= 41 ? 0 : 2), fbLikes: () => 0, thLikes: () => 0, igShares: (s) => (s === 37 ? 2 : s === 38 ? 1 : 0), skip: () => 55 }, '2026-11-10', '2026-12-03');
const outText = run('outlier', outlier, '2026-12-02T05:00:00Z', ['likes per post: PASS', 'EXTEND: the verdict flips without the outlier post(s)', 'Outlier posts (reported always', 'story 036 with 30 likes', 'median 0', 'Without the outlier post(s) (story 036)', 'likes per post: FAIL'], ['KEEP:']);
if (/\): KEEP:/.test(outText)) failures.push('outlier: a single 30-like post must never give KEEP');

// 8. Three shares that all come from ONE story (two networks) are not "3 shares from 2 different posts": the share bar fails.
const oneStory = path.join(root, 'one-story');
writeSnapshots(oneStory, { igLikes: (s) => (s >= 35 && s <= 41 ? 4 : 2), fbLikes: () => 0, thLikes: () => 0, igShares: (s) => (s === 36 ? 2 : 0), thReposts: (s) => (s === 36 ? 1 : 0), skip: () => 55 }, '2026-11-10', '2026-12-03');
run('one story shares', oneStory, '2026-12-02T05:00:00Z', ['shares: FAIL', '3 shares from 1 different stories', 'EXTEND one more week'], ['KEEP:']);

// 9. A test with no outliers lists "none".
run('no outlier listed', keep, '2026-12-02T05:00:00Z', ['Outlier posts (reported always; one post never decides a test alone): none.']);

// 10. A Facebook Reel with no Meta timestamp is still scored (its time comes from the posting record), and the empty row
//     of its deleted old cut is not counted: test 1 still has exactly 7 Facebook posts, one per story.
const noTs = path.join(root, 'no-ts');
writeSnapshots(noTs, { igLikes: () => 2, fbLikes: (s) => (s === 36 ? 5 : 0), thLikes: () => 0, igShares: () => 0, skip: () => 55, fbNoTs: 36 }, '2026-11-10', '2026-12-03');
const noTsText = run('facebook without timestamp', noTs, '2026-12-02T05:00:00Z', []);
if (!/facebook: posts scored \| 7 \|/.test(noTsText)) failures.push('facebook without timestamp: expected 7 Facebook posts scored in test 1 (the timestamp-less Reel kept, its empty old cut skipped)');
if (!/facebook: likes per post \(mean \/ median\) \| 0\.71 \/ 0 \|/.test(noTsText)) failures.push('facebook without timestamp: expected Facebook likes 0.71 / 0 in test 1 (story 36\'s 5 reactions counted)');

// 6. A missing day is reported.
const gap = path.join(root, 'gap');
writeSnapshots(gap, { igLikes: () => 2, fbLikes: () => 0, thLikes: () => 0, igShares: () => 0, skip: () => 55 }, '2026-11-10', '2026-11-14');
fs.rmSync(path.join(gap, '2026-11-12.json'));
run('missing day', gap, '2026-11-15T00:00:00Z', ['MISSING DAYS: 2026-11-12']);

fs.rmSync(root, { recursive: true, force: true });
if (failures.length) {
  console.error(`Scoreboard fixture FAILED:\n- ${failures.join('\n- ')}`);
  process.exit(1);
}
console.log('Scoreboard fixture passed: no snapshots, one snapshot, keep, drop, extend, a single outlier post, shares from one story, a Facebook Reel without a timestamp, a bar written as text, story lists and a missing day all behave as the plan says.');
