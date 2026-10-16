import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.profile_db import init_db, get_connection, get_tiger_profile

DEMO_TIGERS = [
    {
        "tiger_id": "DEMO-TIGER-01",
        "name": "Demo Tiger Alpha",
        "description": "Fictional demo profile for testing tiger re-identification.",
        "image_path": None,
        "is_demo": 1,
    },
    {
        "tiger_id": "DEMO-TIGER-02",
        "name": "Demo Tiger Bravo",
        "description": "Fictional demo profile for testing tiger re-identification.",
        "image_path": None,
        "is_demo": 1,
    },
    {
        "tiger_id": "DEMO-TIGER-03",
        "name": "Demo Tiger Charlie",
        "description": "Fictional demo profile for testing tiger re-identification.",
        "image_path": None,
        "is_demo": 1,
    },
]


def main():
    init_db()

    with get_connection() as connection:
        for tiger in DEMO_TIGERS:
            connection.execute(
                """
                INSERT OR IGNORE INTO tigers
                    (tiger_id, name, description, image_path, is_demo)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    tiger["tiger_id"],
                    tiger["name"],
                    tiger["description"],
                    tiger["image_path"],
                    tiger["is_demo"],
                ),
            )

    print("Demo tiger profiles:")
    for tiger in DEMO_TIGERS:
        print(get_tiger_profile(tiger["tiger_id"]))


if __name__ == "__main__":
    main()