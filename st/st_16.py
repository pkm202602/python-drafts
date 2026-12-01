"""ST- 16 """
# সিলেবাস: ৫১তম প্রিলি. বিষয়ভিত্তিক পরীক্ষা-১৬ (নৈতিকতা, মূল্যবোধ ও সুশাসন)
# পরীক্ষার তারিখ: ২ ডিসেম্বর, ২০২৬ | মোট নম্বর: ১০০ (১০০টি এমসিকিউ)

syllabus = {
    "exam_info": {
        "title": "৫১তম প্রিলি. বিষয়ভিত্তিক পরীক্ষা-১৬ (নৈতিকতা, মূল্যবোধ ও সুশাসন)",
        "exam_date": "২ ডিসেম্বর, ২০২৬",
        "total_marks": 100,
        "total_questions": 100,
        "mark_per_question": 1,
    },
    "subjects": {
        "Ethics_Values_Good_Governance": {
            "marks": 75,
            "topics": [
                "Definition of Values and Good Governance",
                "Relation between Values and Good Governance",
                "General Perception of Values and Good Governance",
                "Importance of Values and Good Governance in the life of an individual as a citizen as well as in the making of society and national ideals",
                "Impact of Values and Good Governance in national development",
                "How the element of Good Governance and Values can be established in society in a given social context",
                "The benefit of Values and Good Governance and the cost society pays adversely in their absence"
            ],
            "reference_books": ["সিলেবাস সংশ্লিষ্ট যেকোনো বই", "লেকচার শিট"]
        },
        "Mathematical_Reasoning": {
            "marks": 5,
            "topics": ["শতকরা"],
            "reference_books": [" প্রদত্ত গণিতের লেকচার শিট", "যে কোনো বই"]
        },
        "Mental_Ability": {
            "marks": 5,
            "sub_category": "যান্ত্রিক দক্ষতা",
            "topics": [
                "আলো বিদ্যুৎ",
                "দর্পণ সম্পর্কিত সমস্যা",
                "কপিকল বা ভার উত্তোলন সম্পর্কিত সমস্যা",
                "চাকা এবং গিয়ার সম্পর্কিত সমস্যা",
                "গিয়ার বড়",
                "বিয়ারিং",
                "ইঞ্জিন সম্পর্কিত সমস্যা"
            ],
            "reference_books": ["IQ Doctor বেসিক মানসিক দক্ষতা -  (রিসার্চ ওয়ার্ক লি.)", "সিলেবাস সংশ্লিষ্ট যেকোনো বই"]
        },
        "English_Literature": {
            "marks": 5,
            "topics": ["W.B. Yeats"],
            "reference_books": ["A Handbook on English Literature (রিসার্চ ওয়ার্ক লি.)", "সিলেবাস সংশ্লিষ্ট যেকোনো বই"]
        },
        "English_Language": {
            "marks": 5,
            "topics": ["Top-Tier Vocabulary লেকচার শীটের Y ও Z বর্ণের সব শব্দ"],
            "reference_books": ["সিলেবাস সংশ্লিষ্ট যেকোনো বই"]
        },
        "Computer_and_ICT": {
            "marks": 5,
            "topics": ["সোশ্যাল নেটওয়ার্কিং (ফেসবুক, টুইটার, ইনস্টাগ্রাম ইত্যাদি)"],
            "reference_books": ["BCS সংক্ষিপ্ত বেসিক কম্পিউটার ও তথ্যপ্রযুক্তি (রিসার্চ ওয়ার্ক লি.)", "সিলেবাস সংশ্লিষ্ট যেকোনো বই"]
        }
    }
}

if __name__ == "__main__":
    print(f"পরীক্ষার নাম: {syllabus['exam_info']['title']}")
    print(f"তারিখ: {syllabus['exam_info']['exam_date']}")
    print(f"মোট নম্বর: {syllabus['exam_info']['total_marks']}\n")
    print("--- বিষয়ভিত্তিক নম্বর বণ্টন ---")
    for subject, details in syllabus['subjects'].items():
        print(f"- {subject}: {details['marks']} নম্বর")

