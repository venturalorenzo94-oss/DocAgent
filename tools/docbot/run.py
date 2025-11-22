import subprocess
import sys
from typing import List


def get_changed_files(base_sha: str, head_sha: str) -> List[str]:
    """
    Ritorna la lista dei file cambiati tra base_sha e head_sha.
    Qui usiamo il repo C++ che è stato fatto checkout nel runner.
    """
    result = subprocess.run(
        ["git", "diff", "--name-only", f"{base_sha}...{head_sha}"],
        capture_output=True,
        text=True,
        check=True,
    )
    files = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    return files


def main():
    if len(sys.argv) != 3:
        print("Usage: python tools/docbot/run.py <BASE_SHA> <HEAD_SHA>")
        sys.exit(1)

    base_sha = sys.argv[1]
    head_sha = sys.argv[2]

    print(f"[docbot] Analizzo diff da {base_sha} a {head_sha}")

    try:
        changed_files = get_changed_files(base_sha, head_sha)
    except subprocess.CalledProcessError as e:
        print("[docbot] Errore durante git diff:", e)
        sys.exit(1)

    if not changed_files:
        print("[docbot] Nessun file modificato 🤷")
        return

    print("[docbot] File modificati nella PR mergiata:")
    for f in changed_files:
        print(f"  - {f}")

    print("[docbot] Fine run (per ora solo log).")


if __name__ == "__main__":
    main()
