"""Tracks ST-16 study progress and scores."""
""" """
"""ST- 16"""
# সিলেবাস: ৫১তম প্রিলি. বিষয়ভিত্তিক পরীক্ষা-১৬ (নৈতিকতা, মূল্যবোধ ও সুশাসন)

syllabus = {
    "exam_info": {
        "title": "৫১তম প্রিলি. বিষয়ভিত্তিক পরীক্ষা-১৬ (নৈতিকতা, মূল্যবোধ ও সুশাসন)",
    },
    "subjects": {
        "Ethics_Values_Good_Governance": {
            "topics": {
                "Definition, Relation, and Importance of Values and Good Governance": False,
                "Impact and Establishment in National Development": False,
            }
        },
    },
}

def track_progress(data):
    """Calculates study completion progress."""
    total_topics = 0
    completed_topics = 0
    for subject, info in data.get("subjects", {}).items():
        for topic, status in info.get("topics", {}).items():
            total_topics += 1
            if status:
                completed_topics += 1
    percentage = (completed_topics / total_topics * 100) if total_topics > 0 else 0
    print(f"Progress: {completed_topics}/{total_topics} topics completed ({percentage:.1f}%)")
