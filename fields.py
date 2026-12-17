"""The questions on the form. The same list drives training, checks and the page."""

FIELDS = [
    {
        "name": "JobTitle",
        "label": "Job title",
        "kind": "choice",
        "options": {
            "Data Scientist": "Data Scientist",
            "Driver": "Driver",
            "Financial Analyst": "Financial Analyst",
            "Graphic Designer": "Graphic Designer",
            "IT": "IT",
            "Manager": "Manager",
            "Marketing Associate": "Marketing Associate",
            "Sales Associate": "Sales Associate",
            "Software Engineer": "Software Engineer",
            "Warehouse Associate": "Warehouse Associate",
        },
        "default": "Software Engineer",
    },
    {
        "name": "Gender",
        "label": "Gender",
        "kind": "choice",
        "options": {
            "Female": "Female",
            "Male": "Male",
        },
        "default": "Female",
    },
    {
        "name": "Age",
        "label": "Age",
        "kind": "number",
        "min": 18,
        "max": 65,
        "step": 1,
        "default": 30,
    },
    {
        "name": "PerfEval",
        "label": "Performance review",
        "kind": "number",
        "min": 1,
        "max": 5,
        "step": 1,
        "default": 4,
        "hint": "1 is low, 5 is high",
    },
    {
        "name": "Education",
        "label": "Education",
        "kind": "choice",
        "options": {
            "High School": "High School",
            "College": "College",
            "Masters": "Masters",
            "PhD": "PhD",
        },
        "default": "College",
    },
    {
        "name": "Dept",
        "label": "Department",
        "kind": "choice",
        "options": {
            "Administration": "Administration",
            "Engineering": "Engineering",
            "Management": "Management",
            "Operations": "Operations",
            "Sales": "Sales",
        },
        "default": "Engineering",
    },
    {
        "name": "Seniority",
        "label": "Seniority",
        "kind": "number",
        "min": 1,
        "max": 5,
        "step": 1,
        "default": 3,
        "hint": "1 is junior, 5 is senior",
    },
]

COLUMNS = [field["name"] for field in FIELDS]
CHOICES = [field["name"] for field in FIELDS if field["kind"] == "choice"]
NUMBERS = [field["name"] for field in FIELDS if field["kind"] == "number"]
