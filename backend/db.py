import sqlite3

DB_PATH = "pitches.db"


def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def get_pitcher_id(full_name: str):
    parts = full_name.split()
    first_name = parts[0]
    last_name = parts[-1]

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT player_id
        FROM players
        WHERE name_use = ? AND name_last = ?
        """,
        (first_name, last_name),
    )

    row = cur.fetchone()
    conn.close()

    return row[0] if row else None




def get_pitch_summary(pitcher_id: int):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT COUNT(*) FROM pitches WHERE pitcher_id = ?",
        (pitcher_id,),
    )
    total_pitches = cur.fetchone()[0]

    if total_pitches == 0:
        conn.close()
        return []

    cur.execute(
        """
        SELECT
            pitch_type,
            COUNT(*) AS count,
            AVG(release_speed),
            AVG(horizontal_break),
            AVG(induced_vertical_break),
            AVG(spin_rate),
            AVG(hit_exit_speed),
            AVG(hit_launch_angle)
        FROM pitches
        WHERE pitcher_id = ?
        GROUP BY pitch_type
        """,
        (pitcher_id,),
    )

    rows = cur.fetchall()
    conn.close()

    summary = []
    for (
        pitch_type,
        count,
        avg_vel,
        avg_hb,
        avg_vb,
        avg_spin,
        avg_exit,
        avg_angle,
    ) in rows:
        if pitch_type is None:
            continue
        summary.append(
            {
                "pitch_type": pitch_type,
                "count": count,
                "usage_percentage": round(count / total_pitches * 100, 2),
                "avg_speed": round(avg_vel or 0, 2),
                "avg_hbreak": round(avg_hb or 0, 2),
                "avg_ivb": round(avg_vb or 0, 2),
                "avg_spin": round(avg_spin or 0, 2),
                "avg_exit_speed": round(avg_exit or 0, 2),
                "avg_launch_angle": round(avg_angle or 0, 2),
            }
        )

    return summary



if __name__ == "__main__":
    name = "Brad Lord"
    pid = get_pitcher_id(name)
    print("Pitcher:", name, "-> pitcher_id:", pid)
    if pid is not None:
        from pprint import pprint

        pprint(get_pitch_summary(pid))
