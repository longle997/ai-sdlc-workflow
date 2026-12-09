#!/usr/bin/env python3
"""Read-only, explicit-file SHA-256 comparator. Not a security boundary.

Use only with trusted baseline, selected non-sensitive files and a stable tree.
Outputs JSON to stdout; no writes. Exit 0 success, 1 mismatch, 2 invalid input.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath, PureWindowsPath


def selected_file(root, name):
    if not isinstance(name, str) or not name or '\\' in name or '\x00' in name:
        raise ValueError('path must be a nonempty relative slash-separated string')
    posix, windows = PurePosixPath(name), PureWindowsPath(name)
    if posix.is_absolute() or windows.drive or windows.root or any(
        part in ('', '.', '..') for part in name.split('/')
    ):
        raise ValueError('absolute, empty or dot path segment rejected')
    candidate = root
    for part in posix.parts:
        candidate = candidate / part
        if candidate.is_symlink():
            raise ValueError('symlink rejected: ' + name)
    if root not in candidate.resolve().parents:
        raise ValueError('path escapes root: ' + name)
    if not candidate.is_file():
        raise ValueError('missing or nonregular file: ' + name)
    return candidate


def digest(root, name):
    h = hashlib.sha256()
    with selected_file(root, name).open('rb') as stream:
        for block in iter(lambda: stream.read(65536), b''):
            h.update(block)
    return h.hexdigest()


def snapshot(root, names):
    if not names or len(names) != len(set(names)):
        raise ValueError('select at least one distinct file')
    return {'schema_version': 1, 'files': {name: digest(root, name) for name in sorted(names)}}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def verify(root, manifest):
    if not isinstance(manifest, dict) or set(manifest) != {'schema_version', 'files'} or type(manifest['schema_version']) is not int or manifest['schema_version'] != 1:
        raise ValueError('invalid manifest schema')
    files = manifest['files']
    if not isinstance(files, dict) or not files:
        raise ValueError('manifest must contain explicit files')
    for name, expected in files.items():
        if not isinstance(expected, str) or not re.fullmatch(r'[0-9a-f]{64}', expected):
            raise ValueError('invalid SHA-256 for ' + name)
    failures = []
    for name, expected in files.items():
        try:
            actual = digest(root, name)
        except (ValueError, OSError) as exc:
            failures.append({'path': name, 'reason': str(exc)})
            continue
        if actual != expected:
            failures.append({'path': name, 'reason': 'content changed'})
    return {'status': 'FAIL' if failures else 'PASS', 'checked': len(files), 'failures': failures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='mode', required=True)
    for mode in ('snapshot', 'verify'):
        sub = commands.add_parser(mode)
        sub.add_argument('--root', required=True, type=Path)
        if mode == 'snapshot':
            sub.add_argument('files', nargs='+')
        else:
            sub.add_argument('--manifest', required=True, type=Path)
    args = parser.parse_args()
    try:
        root = args.root.resolve(strict=True)
        if not root.is_dir():
            raise ValueError('root must be a directory')
        if args.mode == 'snapshot':
            output, status = snapshot(root, args.files), 0
        else:
            with args.manifest.open(encoding='utf-8') as stream:
                manifest = json.load(stream, object_pairs_hook=unique_object)
            output = verify(root, manifest)
            status = 0 if output['status'] == 'PASS' else 1
    except (ValueError, OSError, RuntimeError) as exc:
        output, status = {'status': 'ERROR', 'reason': str(exc)}, 2
    print(json.dumps(output, indent=2, sort_keys=True))
    return status


if __name__ == '__main__':
    sys.exit(main())
