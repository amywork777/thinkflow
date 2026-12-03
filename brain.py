"""CPU-only EEG -> fixed text embeddings -> concept JSON baseline."""
import os
for k in ['OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS']:
    os.environ[k] = '1'
import argparse, csv, hashlib, json, re
from pathlib import Path
import numpy as np
ROOT = Path(__file__).parent

def mm(a, b):
    return np.einsum('ij,jk->ik', a, b, optimize=False)

def norm(x):
    return x / np.maximum(np.linalg.norm(x, axis=-1, keepdims=True), 1e-08)

def features(x):
    x = np.asarray(x, dtype=np.float64)
    if x.shape[-2:] != (17, 100) or not np.isfinite(x).all():
        raise ValueError('Expected finite [...,17,100] preprocessed epochs')
    x = x - x[..., :20].mean(-1, keepdims=True)
    return x[..., 20:80].reshape(-1, 17, 20, 3).mean(-1).reshape(-1, 340)

def embed(rows):
    a = np.zeros((len(rows), 256), np.float64)
    for (i, r) in enumerate(rows):
        for w in re.findall('\\w+', r['word'] + ' ' + r['category'] + ' ' + r['definition']):
            h = int.from_bytes(hashlib.sha256(w.encode()).digest()[:4], 'little')
            a[i, h % 256] += 1 if h & 256 else -1
    return norm(a)

def decode(scores, rows):
    idx = np.argsort(scores)[::-1][:5]
    return {'schema_version': '1.0', 'task': 'stimulus_locked_visual_concept_retrieval', 'not_mind_reading': True, 'calibrated': False, 'concepts': [{'concept': rows[i]['word'], 'cosine_similarity': float(scores[i])} for i in idx], 'attributes': {'category': {'value': rows[idx[0]]['category'] or None, 'source': 'metadata_of_top_retrieved_concept', 'independently_decoded': False}, 'color': None, 'intent': None, 'emotion': None}, 'limitations': ['Four-repeat averaged laboratory EEG; no consumer-headset validation', 'Similarity is not probability']}

def train():
    rng = np.random.default_rng(42)
    rows0 = list(csv.DictReader(open(ROOT / 'data/concepts.csv')))
    labels = [r for r in csv.DictReader(open(ROOT / 'data/dev_labels.csv')) if r['subject'] == '1']
    names = sorted(set((r['concept'] for r in labels)))
    rows = [next((r for r in rows0 if r['concept'] == n)) for n in names]
    y = np.array([names.index(r['concept']) for r in labels])
    raw = np.load(ROOT / 'data/dev_eeg.npy', mmap_mode='r')[0]
    x = features(raw[[int(r['trial']) for r in labels]])
    tr = []
    va = []
    te = []
    for c in range(len(names)):
        ix = rng.permutation(np.flatnonzero(y == c))
        tr.extend(ix[:-4])
        va.extend(ix[-4:-2])
        te.extend(ix[-2:])
    (tr, va, te) = map(np.array, (tr, va, te))
    mu = x[tr].mean(0)
    sd = x[tr].std(0).clip(0.01)
    x = (x - mu) / sd
    e = embed(rows)
    w = rng.normal(0, 0.01, (340, 256)).astype('float64')
    best = -1
    bestw = None
    for epoch in range(120):
        for ids in np.array_split(rng.permutation(tr), max(1, len(tr) // 64)):
            z = mm(x[ids], w)
            zn = norm(z)
            p = mm(zn, e.T) / 0.1
            p -= p.max(1, keepdims=True)
            p = np.exp(p)
            p /= p.sum(1, keepdims=True)
            p[np.arange(len(ids)), y[ids]] -= 1
            g = mm(p, e) / (0.1 * len(ids))
            g = (g - zn * (g * zn).sum(1, keepdims=True)) / np.maximum(np.linalg.norm(z, axis=1, keepdims=True), 1e-08)
            w -= 0.015 * (mm(x[ids].T, g) + 0.001 * w)
        score = (np.argmax(mm(norm(mm(x[va], w)), e.T), axis=1) == y[va]).mean()
        if score > best:
            best = score
            bestw = w.copy()
            chosen = epoch
    assert np.isfinite(bestw).all(), 'Nonfinite model'
    s = mm(norm(mm(x[te], bestw)), e.T)
    assert np.isfinite(s).all(), 'Nonfinite predictions'
    rank = np.argsort(-s, axis=1)
    metrics = {'dataset': 'THINGS-EEG2 derived dev subset, repurposed with local split', 'subject': 1, 'seed': 42, 'candidates': len(rows), 'train_n': len(tr), 'validation_n': len(va), 'test_n': len(te), 'selected_epoch': chosen, 'input': '4-repeat averaged epochs', 'split': 'within subject, held-out photos/trials, seen concepts; NOT zero shot or cross subject', 'embedding': '256D signed hashed word embeddings (not CLIP)', 'top_k': {str(k): {'accuracy': float(np.mean(np.any(rank[:, :k] == y[te, None], axis=1))), 'chance': k / len(rows)} for k in [1, 5, 10]}, 'permutation_top1': float(np.mean(rank[:, 0] == rng.permutation(y[te])))}
    out = ROOT / 'results'
    out.mkdir(exist_ok=True)
    (out / 'metrics.json').write_text(json.dumps(metrics, indent=2))
    (out / 'concepts.json').write_text(json.dumps(rows))
    np.savez(out / 'encoder.npz', w=bestw, mean=mu, std=sd, text=e)
    np.savez(out / 'split.npz', train=tr, validation=va, test=te)
    np.save(out / 'example_epoch.npy', raw[int(labels[te[0]]['trial'])])
    result = decode(s[0], rows)
    result['evaluation_ground_truth'] = rows[y[te[0]]]['word']
    (out / 'example.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(metrics, indent=2))

def infer(path):
    m = np.load(ROOT / 'results/encoder.npz')
    rows = json.loads((ROOT / 'results/concepts.json').read_text())
    x = features(np.load(path))
    return decode(mm(norm(mm((x - m['mean']) / m['std'], m['w'])), m['text'].T)[0], rows)
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('command', choices=['train', 'infer'])
    p.add_argument('--epoch')
    a = p.parse_args()
    if a.command == 'train':
        train()
    else:
        print(json.dumps(infer(a.epoch), indent=2))
