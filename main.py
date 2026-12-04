from pathlib import Path

ALIBI = "I cut the Wi-Fi when the recruiter asked about your greatest weakness; I figured a live demo would save time."


def main():
    if not 1 <= len(ALIBI) <= 140 or ALIBI != ALIBI.strip() or len(ALIBI.splitlines()) != 1:
        raise ValueError('Expected one nonblank line of at most 140 characters.')
    target = Path('/output/entry.txt')
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ALIBI.encode('utf-8'))


if __name__ == '__main__':
    main()
