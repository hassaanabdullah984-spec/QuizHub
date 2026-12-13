
from quizzes.db import questions_collection

question_bank = {
    "Programming Fundamentals": [
        ("What is a variable?", ["A storage location", "A loop", "A function", "An operator"], 0, "A variable stores data."),
        ("Which symbol ends most C++ statements?", [".", ",", ";", ":"], 2, "A semicolon ends most C++ statements."),
        ("Which data type stores whole numbers?", ["float", "int", "char", "bool"], 1, "int stores integer values."),
        ("Which loop executes at least once?", ["for", "while", "do-while", "None"], 2, "do-while executes before checking its condition."),
        ("Which keyword defines a function with no return value?", ["int", "return", "void", "float"], 2, "void indicates no return value.")
    ],

    "Calculus and Analytical Geometry": [
        ("What is the derivative of x²?", ["x", "2x", "x²", "2"], 1, "The derivative of x² is 2x."),
        ("What is the integral of 1 with respect to x?", ["1", "x", "x²", "0"], 1, "The integral is x plus a constant."),
        ("What is the slope of a horizontal line?", ["0", "1", "Undefined", "-1"], 0, "A horizontal line has zero slope."),
        ("What is the distance formula based on?", ["Pythagorean theorem", "Newton's law", "Probability", "Matrices"], 0, "The distance formula comes from the Pythagorean theorem."),
        ("What is the derivative of a constant?", ["1", "0", "x", "Undefined"], 1, "The derivative of a constant is zero.")
    ],

    "Applied Physics": [
        ("What is the SI unit of force?", ["Joule", "Newton", "Watt", "Pascal"], 1, "Force is measured in Newtons."),
        ("What is the SI unit of energy?", ["Newton", "Joule", "Ampere", "Volt"], 1, "Energy is measured in Joules."),
        ("Which law states F = ma?", ["Newton's first law", "Newton's second law", "Newton's third law", "Ohm's law"], 1, "Newton's second law relates force, mass and acceleration."),
        ("What is the speed of light approximately?", ["3 × 10⁸ m/s", "300 m/s", "1500 m/s", "3 × 10⁴ m/s"], 0, "Light travels at approximately 3 × 10⁸ metres per second in vacuum."),
        ("What is the SI unit of electric current?", ["Volt", "Ohm", "Ampere", "Watt"], 2, "Electric current is measured in amperes.")
    ],

    "Introduction to Computing": [
        ("What is the brain of a computer?", ["RAM", "CPU", "Monitor", "Keyboard"], 1, "The CPU processes instructions."),
        ("Which memory is volatile?", ["ROM", "Hard disk", "RAM", "DVD"], 2, "RAM loses its contents when power is removed."),
        ("What does URL stand for?", ["Uniform Resource Locator", "Universal Record Link", "User Resource List", "Unified Reference Language"], 0, "URL stands for Uniform Resource Locator."),
        ("Which device is used to input text?", ["Monitor", "Printer", "Keyboard", "Speaker"], 2, "A keyboard is an input device."),
        ("What is binary based on?", ["Base 2", "Base 8", "Base 10", "Base 16"], 0, "Binary uses only 0 and 1.")
    ],

    "English Composition": [
        ("Which is a noun?", ["Run", "Beautiful", "Teacher", "Quickly"], 2, "A teacher is a person, so it is a noun."),
        ("Which sentence is grammatically correct?", ["She go to school.", "She goes to school.", "She going school.", "She gone school."], 1, "She goes to school is grammatically correct."),
        ("What is a synonym of 'happy'?", ["Sad", "Angry", "Joyful", "Tired"], 2, "Joyful means happy."),
        ("What is the purpose of a thesis statement?", ["Introduce the main argument", "End every paragraph", "List references", "Define punctuation"], 0, "A thesis statement presents the main argument or idea."),
        ("Which punctuation mark ends a question?", [".", "!", "?", ","], 2, "A question mark ends an interrogative sentence.")
    ]
}


for subject, entries in question_bank.items():

    questions = []

    for question, options, answer_index, explanation in entries:

        questions.append({
            "subject": subject,
            "question": question,
            "options": options,
            "answer": options[answer_index],
            "explanation": explanation
        })

    questions_collection.delete_many({"subject": subject})

    if questions:
        questions_collection.insert_many(questions)

    print(f"{subject}: {len(questions)} questions added")


print("\nSemester 1 question setup completed!")

# ==========================================
# SEMESTER 2 QUESTIONS
# ==========================================

semester_2 = {
    "Object-Oriented Programming": [
        ("What does OOP stand for?", ["Object-Oriented Programming", "Online Operating Process", "Object Order Program", "Open Output Programming"], 0, "OOP stands for Object-Oriented Programming."),
        ("What is a class?", ["A loop", "A blueprint for objects", "A variable", "An operator"], 1, "A class is a blueprint for creating objects."),
        ("What is inheritance?", ["Deleting a class", "Acquiring features from another class", "Creating a loop", "Printing output"], 1, "Inheritance allows one class to acquire features of another."),
        ("Which concept allows different implementations of the same interface?", ["Encapsulation", "Polymorphism", "Iteration", "Compilation"], 1, "Polymorphism allows different forms of behavior."),
        ("What is encapsulation?", ["Combining data and methods", "Deleting objects", "Running loops", "Sorting arrays"], 0, "Encapsulation combines data and methods into one unit.")
    ],

    "Discrete Structures": [
        ("What is a set?", ["A collection of distinct elements", "A programming loop", "A database", "A computer device"], 0, "A set is a collection of distinct elements."),
        ("What is the empty set?", ["A set with one element", "A set with no elements", "An infinite set", "A universal set"], 1, "The empty set contains no elements."),
        ("What does AND represent in logic?", ["Disjunction", "Conjunction", "Negation", "Implication"], 1, "AND is logical conjunction."),
        ("How many elements are in the power set of a set with 3 elements?", ["3", "6", "8", "9"], 2, "A power set has 2^n elements, so 2^3 = 8."),
        ("What is a relation?", ["A subset of a Cartesian product", "A computer program", "A number system", "A programming language"], 0, "A relation is a subset of a Cartesian product.")
    ],

    "Digital Logic Design": [
        ("Which gate produces output 1 only when all inputs are 1?", ["OR", "AND", "NOT", "XOR"], 1, "AND produces 1 when all inputs are 1."),
        ("Which gate reverses its input?", ["AND", "OR", "NOT", "NAND"], 2, "NOT produces the complement of its input."),
        ("What is the binary representation of decimal 5?", ["100", "101", "110", "111"], 1, "Decimal 5 is binary 101."),
        ("How many inputs does a basic NOT gate have?", ["1", "2", "3", "4"], 0, "A NOT gate has one input."),
        ("Which law states A + 0 = A in Boolean algebra?", ["Identity law", "Complement law", "De Morgan's law", "Null law"], 0, "This is the Boolean identity law.")
    ],

    "Communication Skills": [
        ("What is effective communication?", ["Clear exchange of information", "Speaking without listening", "Using difficult words", "Avoiding feedback"], 0, "Effective communication involves clear information exchange."),
        ("Which is a form of non-verbal communication?", ["Email", "Body language", "Report", "Letter"], 1, "Body language communicates without words."),
        ("What is active listening?", ["Ignoring the speaker", "Carefully understanding the speaker", "Interrupting frequently", "Changing the topic"], 1, "Active listening involves paying attention and understanding."),
        ("What is the purpose of feedback?", ["To improve communication", "To create confusion", "To stop discussion", "To avoid questions"], 0, "Feedback helps improve understanding and performance."),
        ("Which is important in a formal presentation?", ["Clear structure", "Unrelated information", "No preparation", "Speaking too quickly"], 0, "A clear structure makes a presentation easier to follow.")
    ],

    "Linear Algebra": [
        ("What is a matrix?", ["A rectangular arrangement of numbers", "A programming loop", "A database", "A graph only"], 0, "A matrix arranges values in rows and columns."),
        ("What is the identity matrix?", ["A matrix with all zeros", "A square matrix with ones on the main diagonal", "A matrix with no rows", "A matrix with all twos"], 1, "An identity matrix has ones on its main diagonal and zeros elsewhere."),
        ("What is the determinant defined for?", ["Square matrices", "Only vectors", "All sets", "Strings"], 0, "A determinant is defined for square matrices."),
        ("What is a vector?", ["A quantity with magnitude and direction", "A database table", "A programming error", "A matrix inverse"], 0, "A vector has magnitude and direction."),
        ("What is the transpose of a matrix?", ["Changing rows into columns", "Multiplying by zero", "Finding its determinant", "Deleting its values"], 0, "Transpose swaps rows and columns.")
    ]
}


for subject, entries in semester_2.items():

    questions = []

    for question, options, answer_index, explanation in entries:

        questions.append({
            "subject": subject,
            "question": question,
            "options": options,
            "answer": options[answer_index],
            "explanation": explanation
        })

    questions_collection.delete_many({"subject": subject})

    questions_collection.insert_many(questions)

    print(f"{subject}: {len(questions)} questions added")


print("\nSemester 2 question setup completed!")

# ==========================================
# SEMESTER 3 QUESTIONS
# ==========================================

semester_3 = {
    "Data Structures and Algorithms": [
        ("Which data structure follows LIFO?", ["Queue", "Stack", "Tree", "Graph"], 1, "Stack follows Last In First Out."),
        ("Which data structure follows FIFO?", ["Stack", "Tree", "Queue", "Graph"], 2, "Queue follows First In First Out."),
        ("What is the average time complexity of binary search?", ["O(n)", "O(n²)", "O(log n)", "O(1)"], 2, "Binary search repeatedly divides the search space."),
        ("Which algorithm finds the shortest path with non-negative edge weights?", ["Bubble Sort", "Dijkstra's Algorithm", "Linear Search", "Insertion Sort"], 1, "Dijkstra's algorithm finds shortest paths."),
        ("Which data structure is commonly used in BFS?", ["Stack", "Queue", "Heap", "Array only"], 1, "BFS uses a queue to explore nodes level by level.")
    ],

    "Computer Organization and Assembly Language": [
        ("What does CPU stand for?", ["Central Processing Unit", "Computer Power Unit", "Central Program Utility", "Control Processing User"], 0, "CPU stands for Central Processing Unit."),
        ("Which register stores the address of the next instruction?", ["Accumulator", "Program Counter", "Stack Pointer", "Data Register"], 1, "The Program Counter stores the next instruction address."),
        ("What is assembly language?", ["High-level language", "Low-level programming language", "Database language", "Markup language"], 1, "Assembly language uses mnemonic instructions."),
        ("Which number system does a computer use internally?", ["Decimal", "Binary", "Roman", "Octal only"], 1, "Computers internally use binary."),
        ("What does ALU stand for?", ["Arithmetic Logic Unit", "Advanced Language Utility", "Array Logic User", "Automatic Link Unit"], 0, "ALU performs arithmetic and logical operations.")
    ],

    "Database Systems": [
        ("What does DBMS stand for?", ["Database Management System", "Data Backup Management Software", "Digital Base Machine System", "Database Memory Service"], 0, "DBMS stands for Database Management System."),
        ("Which SQL command retrieves records?", ["INSERT", "UPDATE", "SELECT", "DELETE"], 2, "SELECT retrieves records from a table."),
        ("What is a primary key?", ["Duplicate value", "Unique record identifier", "Table password", "Column description"], 1, "A primary key uniquely identifies each record."),
        ("What is normalization?", ["Increasing duplicates", "Reducing data redundancy", "Deleting tables", "Creating passwords"], 1, "Normalization reduces redundancy."),
        ("Which SQL command adds new records?", ["SELECT", "INSERT", "DROP", "ALTER"], 1, "INSERT adds records to a table.")
    ],

    "Probability and Statistics": [
        ("What is the probability of an impossible event?", ["0", "1", "0.5", "100"], 0, "An impossible event has probability zero."),
        ("What is the probability of a certain event?", ["0", "0.25", "0.5", "1"], 3, "A certain event has probability one."),
        ("What is the mean?", ["Middle value", "Average value", "Most frequent value", "Range"], 1, "Mean is calculated by dividing the sum by the number of values."),
        ("What is the median?", ["Average", "Middle value", "Most frequent value", "Largest value"], 1, "Median is the middle value in ordered data."),
        ("What is the mode?", ["Smallest value", "Largest value", "Most frequent value", "Average"], 2, "Mode is the most frequently occurring value.")
    ],

    "Software Engineering": [
        ("What is Software Engineering?", ["Hardware design", "Systematic software development", "A programming language", "An operating system"], 1, "Software Engineering is a systematic approach to software development."),
        ("Which model follows sequential development phases?", ["Agile", "Spiral", "Waterfall", "Prototype"], 2, "The Waterfall model follows sequential phases."),
        ("What does SDLC stand for?", ["Software Development Life Cycle", "System Data Language Control", "Software Design Life Code", "System Development Link Connection"], 0, "SDLC means Software Development Life Cycle."),
        ("Which phase identifies user requirements?", ["Testing", "Maintenance", "Requirement Analysis", "Coding"], 2, "Requirement Analysis identifies user needs."),
        ("What is software testing used for?", ["Finding defects", "Increasing brightness", "Installing hardware", "Creating networks"], 0, "Testing identifies defects and checks software quality.")
    ]
}


for subject, entries in semester_3.items():

    questions = []

    for question, options, answer_index, explanation in entries:

        questions.append({
            "subject": subject,
            "question": question,
            "options": options,
            "answer": options[answer_index],
            "explanation": explanation
        })

    questions_collection.delete_many({"subject": subject})
    questions_collection.insert_many(questions)

    print(f"{subject}: {len(questions)} questions added")


print("\nSemester 3 question setup completed!")

# ==========================================
# SEMESTER 4 QUESTIONS
# ==========================================

semester_4 = {
    "Operating Systems": [
        ("What is an operating system?", ["Web browser", "System software managing computer resources", "Programming language", "Database"], 1, "An operating system manages hardware and software resources."),
        ("What is a process?", ["Program in execution", "Keyboard", "Storage device", "Programming error"], 0, "A process is a program currently executing."),
        ("Which algorithm is used for CPU scheduling?", ["FCFS", "HTML", "SQL", "CSS"], 0, "First Come First Served is a CPU scheduling algorithm."),
        ("What is deadlock?", ["Computer shutdown", "Processes waiting indefinitely for resources", "Memory allocation", "File creation"], 1, "Deadlock occurs when processes wait indefinitely for resources."),
        ("Which memory management technique divides memory into fixed-size blocks?", ["Segmentation", "Paging", "Compilation", "Scheduling"], 1, "Paging divides memory into fixed-size pages and frames.")
    ],

    "Design and Analysis of Algorithms": [
        ("What does algorithm complexity measure?", ["Color of output", "Time and space requirements", "Screen size", "File type"], 1, "Complexity measures time and space requirements."),
        ("What is the time complexity of linear search?", ["O(1)", "O(log n)", "O(n)", "O(n²)"], 2, "Linear search may examine every element."),
        ("Which technique divides a problem into smaller subproblems?", ["Divide and Conquer", "Encryption", "Compilation", "Normalization"], 0, "Divide and Conquer solves smaller subproblems."),
        ("Which algorithm uses a greedy approach to find a minimum spanning tree?", ["Kruskal's Algorithm", "Binary Search", "Bubble Sort", "Linear Search"], 0, "Kruskal's algorithm uses a greedy strategy."),
        ("What is Big O notation used for?", ["Describing asymptotic upper bounds", "Naming variables", "Drawing flowcharts", "Storing data"], 0, "Big O describes an asymptotic upper bound on growth.")
    ],

    "Computer Networks": [
        ("What does LAN stand for?", ["Local Area Network", "Large Access Node", "Linked Application Network", "Long Area Number"], 0, "LAN means Local Area Network."),
        ("Which device connects different networks?", ["Keyboard", "Router", "Monitor", "Printer"], 1, "A router forwards packets between networks."),
        ("How many layers are in the OSI model?", ["4", "5", "7", "8"], 2, "The OSI model has seven layers."),
        ("Which protocol is used to browse secure websites?", ["FTP", "HTTPS", "SMTP", "Telnet"], 1, "HTTPS provides encrypted web communication."),
        ("What is an IP address used for?", ["Identifying a device on a network", "Printing documents", "Editing images", "Storing passwords"], 0, "An IP address identifies a device on an IP network.")
    ],

    "Theory of Automata": [
        ("What is an automaton?", ["An abstract computational machine", "A database", "A web browser", "An operating system"], 0, "An automaton is an abstract model of computation."),
        ("What does DFA stand for?", ["Deterministic Finite Automaton", "Digital Function Array", "Data File Access", "Direct Format Algorithm"], 0, "DFA means Deterministic Finite Automaton."),
        ("What is a finite automaton used to recognize?", ["Regular languages", "Only images", "Database tables", "Hardware circuits"], 0, "Finite automata recognize regular languages."),
        ("Which machine has a stack as memory?", ["DFA", "PDA", "Basic counter", "Boolean gate"], 1, "A Pushdown Automaton uses a stack."),
        ("What is an alphabet in automata theory?", ["A finite set of symbols", "A computer keyboard", "A programming function", "A database record"], 0, "An alphabet is a finite non-empty set of symbols.")
    ],

    "Web Engineering": [
        ("Which language structures web pages?", ["CSS", "HTML", "Python", "SQL"], 1, "HTML defines webpage structure."),
        ("What does CSS stand for?", ["Computer Style System", "Cascading Style Sheets", "Creative Software System", "Colorful Sheet Syntax"], 1, "CSS means Cascading Style Sheets."),
        ("Which language adds interactivity to web pages?", ["JavaScript", "HTML", "SQL", "XML"], 0, "JavaScript adds interactive behavior."),
        ("Which HTML tag creates a hyperlink?", ["<p>", "<img>", "<a>", "<h1>"], 2, "The anchor tag creates hyperlinks."),
        ("What does HTTP stand for?", ["HyperText Transfer Protocol", "HighText Technical Program", "Home Tool Transfer Protocol", "Hyper Transfer Text Process"], 0, "HTTP means HyperText Transfer Protocol.")
    ]
}


for subject, entries in semester_4.items():

    questions = []

    for question, options, answer_index, explanation in entries:

        questions.append({
            "subject": subject,
            "question": question,
            "options": options,
            "answer": options[answer_index],
            "explanation": explanation
        })

    questions_collection.delete_many({"subject": subject})
    questions_collection.insert_many(questions)

    print(f"{subject}: {len(questions)} questions added")


print("\nSemester 4 question setup completed!")

# ==========================================
# SEMESTER 5 QUESTIONS
# ==========================================

semester_5 = {
    "Artificial Intelligence": [
        ("What does AI stand for?", ["Automated Internet", "Artificial Intelligence", "Advanced Information", "Applied Integration"], 1, "AI stands for Artificial Intelligence."),
        ("Which search algorithm uses a heuristic?", ["Breadth First Search", "Depth First Search", "A* Search", "Linear Search"], 2, "A* uses a heuristic to guide its search."),
        ("What is machine learning?", ["A type of hardware", "A branch of AI that learns from data", "A database system", "A programming editor"], 1, "Machine learning enables systems to learn patterns from data."),
        ("Which is an example of an uninformed search algorithm?", ["A* Search", "Greedy Best First Search", "Breadth First Search", "Hill Climbing"], 2, "Breadth First Search does not use heuristic information."),
        ("What is an expert system?", ["A system that uses expert knowledge", "A computer game", "A network cable", "A text editor"], 0, "Expert systems use knowledge and rules to solve specialized problems.")
    ],

    "Information Security": [
        ("What is confidentiality?", ["Keeping information private from unauthorized access", "Deleting information", "Sharing passwords", "Increasing internet speed"], 0, "Confidentiality protects information from unauthorized disclosure."),
        ("What does encryption do?", ["Converts data into an unreadable form", "Deletes data", "Copies files", "Improves hardware"], 0, "Encryption protects information by transforming it into ciphertext."),
        ("What is authentication?", ["Verifying identity", "Deleting accounts", "Compressing files", "Creating networks"], 0, "Authentication verifies the identity of a user or system."),
        ("What is a firewall?", ["A network security system", "A programming language", "A storage device", "An operating system"], 0, "A firewall monitors and controls network traffic."),
        ("What does CIA stand for in information security?", ["Confidentiality, Integrity, Availability", "Control, Internet, Access", "Computer, Information, Authentication", "Cyber, Identity, Application"], 0, "CIA represents the three core security principles.")
    ],

    "Software Design and Architecture": [
        ("What is software architecture?", ["The high-level structure of software", "A programming error", "A database record", "A testing tool"], 0, "Software architecture defines the high-level organization of a system."),
        ("What is modularity?", ["Dividing software into smaller components", "Combining all code into one file", "Deleting functions", "Removing databases"], 0, "Modularity divides a system into manageable components."),
        ("What is coupling?", ["Dependency between software modules", "A type of database", "A programming language", "A testing method"], 0, "Coupling measures dependencies between modules."),
        ("What does UML stand for?", ["Unified Modeling Language", "Universal Machine Logic", "User Management Link", "Unified Memory List"], 0, "UML means Unified Modeling Language."),
        ("What is cohesion?", ["Relatedness of responsibilities within a module", "Connection between computers", "A network protocol", "A database key"], 0, "High cohesion means a module has closely related responsibilities.")
    ],

    "Compiler Construction": [
        ("What is a compiler?", ["A program that translates source code", "A web browser", "A database", "An operating system"], 0, "A compiler translates source code into another form, often machine code."),
        ("What is lexical analysis?", ["Breaking source code into tokens", "Executing programs", "Managing memory", "Designing interfaces"], 0, "Lexical analysis converts characters into tokens."),
        ("What is syntax analysis?", ["Checking grammatical structure", "Connecting networks", "Encrypting files", "Creating databases"], 0, "Syntax analysis checks whether tokens follow grammar rules."),
        ("What is an example of an intermediate representation?", ["Three-address code", "HTML page", "JPEG image", "Network packet"], 0, "Three-address code is a common intermediate representation."),
        ("Which phase improves generated code?", ["Code optimization", "Lexical analysis", "Tokenization", "Input reading"], 0, "Code optimization improves efficiency while preserving program behavior.")
    ],

    "Human Computer Interaction": [
        ("What does HCI stand for?", ["Human Computer Interaction", "Hardware Control Interface", "Human Code Integration", "High Computing Internet"], 0, "HCI means Human Computer Interaction."),
        ("What is usability?", ["How easily users can use a system", "The size of a computer", "Internet speed", "Programming complexity"], 0, "Usability measures how effectively and easily users can use a system."),
        ("What is a prototype?", ["An early model of a design", "A final database", "A network cable", "An operating system"], 0, "A prototype is an early version used to test design ideas."),
        ("What is user feedback?", ["Information about user experience", "A programming language", "A hardware component", "A database query"], 0, "User feedback helps designers improve a product."),
        ("Which principle improves interface consistency?", ["Using similar design patterns", "Changing layouts randomly", "Hiding navigation", "Using unrelated colors"], 0, "Consistency makes interfaces easier to learn and use.")
    ]
}


for subject, entries in semester_5.items():

    questions = []

    for question, options, answer_index, explanation in entries:

        questions.append({
            "subject": subject,
            "question": question,
            "options": options,
            "answer": options[answer_index],
            "explanation": explanation
        })

    questions_collection.delete_many({"subject": subject})
    questions_collection.insert_many(questions)

    print(f"{subject}: {len(questions)} questions added")


print("\nSemester 5 question setup completed!")

# =========================================
# SEMESTER 6 QUESTIONS
# =========================================

semester_6 = {
    "Machine Learning": [
        ("What is machine learning?", ["A type of database", "A field of AI that learns from data", "A programming language", "An operating system"], 1, "Machine learning allows systems to learn from data."),
        ("Which library is commonly used for machine learning in Python?", ["NumPy", "Scikit-learn", "Django", "Pygame"], 1, "Scikit-learn provides machine learning algorithms."),
        ("What is supervised learning?", ["Learning without data", "Learning using labeled data", "Learning through hardware", "Learning without training"], 1, "Supervised learning uses labeled training data."),
        ("Which algorithm is used for classification?", ["KNN", "HTML", "CSS", "SQL"], 0, "KNN can be used for classification."),
        ("What is overfitting?", ["Model performs well on all data", "Model memorizes training data", "Model has no data", "Model stops learning"], 1, "Overfitting occurs when a model memorizes training data.")
    ],

    "Mobile Application Development": [
        ("Which language is commonly used for Android development?", ["Java", "HTML only", "SQL", "CSS"], 0, "Java is commonly used for Android development."),
        ("What is an APK?", ["Android application package", "A database", "A programming language", "An image format"], 0, "APK is the package file format for Android apps."),
        ("What is an Activity in Android?", ["A screen of an application", "A database table", "A network cable", "An image"], 0, "An Activity represents a screen in an Android application."),
        ("Which language is officially supported for Android development?", ["Kotlin", "PHP", "C", "Ruby"], 0, "Kotlin is officially supported for Android development."),
        ("What is an emulator?", ["A virtual device", "A database", "A compiler only", "A website"], 0, "An emulator simulates a mobile device.")
    ],

    "Information Systems": [
        ("What is an information system?", ["A system that collects and processes information", "A programming language", "A computer game", "A printer"], 0, "Information systems collect, process, store, and distribute information."),
        ("What does MIS stand for?", ["Management Information System", "Mobile Internet Service", "Main Input System", "Machine Information Software"], 0, "MIS stands for Management Information System."),
        ("Which is a component of an information system?", ["People", "Processes", "Technology", "All of these"], 3, "People, processes, and technology are components of information systems."),
        ("What is the purpose of a database?", ["Store and organize data", "Create animations", "Design hardware", "Run electricity"], 0, "A database stores and organizes information."),
        ("What does TPS stand for?", ["Transaction Processing System", "Technical Programming Software", "Total Processing Service", "Text Publishing System"], 0, "TPS stands for Transaction Processing System.")
    ],

    "Data Science": [
        ("What is data science?", ["Extracting knowledge from data", "Only designing websites", "Repairing computers", "Creating hardware"], 0, "Data science extracts useful insights from data."),
        ("Which Python library is used for data analysis?", ["Pandas", "Django", "Pygame", "Tkinter"], 0, "Pandas is commonly used for data analysis."),
        ("What is a dataset?", ["A collection of data", "A programming language", "A computer device", "A network"], 0, "A dataset is a collection of related data."),
        ("Which graph is useful for showing proportions?", ["Pie chart", "Line of code", "Flowchart", "Table of contents"], 0, "A pie chart displays proportions of a whole."),
        ("What is data cleaning?", ["Removing or correcting incorrect data", "Deleting all software", "Installing an operating system", "Creating a website"], 0, "Data cleaning improves data quality.")
    ],

    "Cloud Computing": [
        ("What is cloud computing?", ["Delivering computing services over the internet", "Using only local files", "A programming language", "A computer virus"], 0, "Cloud computing provides computing services over the internet."),
        ("Which is a cloud service provider?", ["Amazon Web Services", "Microsoft Word", "Notepad", "Paint"], 0, "AWS is a cloud service provider."),
        ("What does SaaS stand for?", ["Software as a Service", "System as a Server", "Storage as a System", "Software and Security"], 0, "SaaS stands for Software as a Service."),
        ("Which cloud model provides virtual machines?", ["IaaS", "SaaS", "HTML", "CSS"], 0, "IaaS provides infrastructure such as virtual machines."),
        ("What is scalability in cloud computing?", ["Increasing or decreasing resources as needed", "Deleting all data", "Changing a password", "Turning off the internet"], 0, "Scalability means adjusting resources according to demand.")
    ]
}

for subject, question_list in semester_6.items():
    questions_collection.delete_many({"subject": subject})

    questions = []

    for question, options, answer_index, explanation in question_list:
        questions.append({
            "subject": subject,
            "question": question,
            "options": options,
            "answer": options[answer_index],
            "explanation": explanation
        })

    questions_collection.insert_many(questions)

    print(f"{subject}: {len(questions)} questions added")

print("Semester 6 completed!")

# =========================================
# SEMESTER 7 QUESTIONS
# =========================================

semester_7 = {
    "Cyber Security": [
        ("What is cyber security?", ["Protecting systems and data from digital attacks", "Creating websites", "Designing games", "Writing documents"], 0, "Cyber security protects systems, networks, and data."),
        ("What is phishing?", ["A fraudulent attempt to steal information", "A programming language", "A database", "A computer part"], 0, "Phishing tricks users into revealing sensitive information."),
        ("What is a firewall?", ["A network security system", "A web browser", "A database table", "A programming language"], 0, "A firewall monitors and controls network traffic."),
        ("What does encryption do?", ["Converts data into unreadable form", "Deletes data", "Prints documents", "Increases screen brightness"], 0, "Encryption protects information by converting it into ciphertext."),
        ("What is malware?", ["Malicious software", "A safe website", "A computer monitor", "A database"], 0, "Malware is software designed to harm or exploit systems.")
    ],

    "Big Data Analytics": [
        ("What is big data?", ["Extremely large and complex datasets", "A small text file", "A programming language", "A computer screen"], 0, "Big data involves datasets that are difficult to process using traditional methods."),
        ("What does Hadoop provide?", ["A framework for distributed data processing", "A web browser", "An operating system only", "A photo editor"], 0, "Hadoop supports distributed storage and processing of large datasets."),
        ("What are the 3 Vs of big data?", ["Volume, Velocity, Variety", "Value, Video, Voice", "Visual, Virtual, Variable", "Version, View, Vector"], 0, "The traditional 3 Vs are Volume, Velocity, and Variety."),
        ("What is data analytics?", ["Examining data to discover useful information", "Creating hardware", "Installing software", "Writing HTML only"], 0, "Data analytics examines data to find patterns and insights."),
        ("Which tool is commonly associated with big data processing?", ["Apache Spark", "MS Paint", "Notepad", "Calculator"], 0, "Apache Spark is used for large-scale data processing.")
    ],

    "Professional Practices": [
        ("What is professional ethics?", ["Principles guiding professional behavior", "A programming language", "A database", "A computer network"], 0, "Professional ethics guide responsible workplace behavior."),
        ("What is teamwork?", ["Working together toward a common goal", "Working without communication", "Avoiding responsibility", "Ignoring others"], 0, "Teamwork involves cooperation to achieve shared goals."),
        ("What is plagiarism?", ["Using someone else's work without proper credit", "Writing original work", "Giving references", "Working in a team"], 0, "Plagiarism means presenting another person's work as your own."),
        ("Why is communication important?", ["It helps share information clearly", "It stops teamwork", "It creates errors", "It prevents learning"], 0, "Good communication supports collaboration and understanding."),
        ("What is a deadline?", ["The final time to complete a task", "A programming tool", "A computer part", "A type of database"], 0, "A deadline is the time by which work must be completed.")
    ],

    "Final Year Project I": [
        ("What is the first major step in a project?", ["Problem identification", "Final presentation", "Project deletion", "Software installation"], 0, "A project begins by identifying a problem or need."),
        ("What is a project proposal?", ["A document describing the planned project", "A final exam", "A programming language", "A database backup"], 0, "A proposal explains the project's purpose, scope, and plan."),
        ("What is a project objective?", ["A specific goal the project aims to achieve", "A computer device", "A programming error", "A network cable"], 0, "Objectives describe what the project intends to accomplish."),
        ("What is a literature review?", ["Reviewing existing research on a topic", "Writing source code only", "Testing hardware", "Creating a database"], 0, "A literature review examines previous work related to the project."),
        ("Why is project documentation important?", ["It records project details and decisions", "It removes project requirements", "It replaces testing", "It prevents teamwork"], 0, "Documentation records the design, development, and decisions.")
    ]
}

for subject, question_list in semester_7.items():
    questions_collection.delete_many({"subject": subject})

    questions = []

    for question, options, answer_index, explanation in question_list:
        questions.append({
            "subject": subject,
            "question": question,
            "options": options,
            "answer": options[answer_index],
            "explanation": explanation
        })

    questions_collection.insert_many(questions)

    print(f"{subject}: {len(questions)} questions added")

print("Semester 7 completed!")

# =========================================
# SEMESTER 8 QUESTIONS
# =========================================

semester_8 = {
    "Final Year Project II": [
        ("What is the main purpose of Final Year Project II?", ["Complete and evaluate the project", "Choose a university", "Learn typing", "Install an operating system"], 0, "FYP II focuses on completing, testing, and evaluating the project."),
        ("What is software testing?", ["Checking software for errors", "Creating a logo", "Deleting source code", "Installing hardware"], 0, "Testing identifies defects and checks whether software works correctly."),
        ("What is deployment?", ["Making software available for use", "Deleting a project", "Writing a proposal", "Drawing a flowchart"], 0, "Deployment makes an application available in its target environment."),
        ("What is a project demonstration?", ["Showing how the completed project works", "Deleting the database", "Writing an exam", "Installing a compiler"], 0, "A demonstration presents the project's functionality."),
        ("What is a final project report?", ["A document describing the completed project", "A programming language", "A network device", "A database query"], 0, "The report documents the project's work, results, and conclusions.")
    ],

    "Entrepreneurship": [
        ("What is entrepreneurship?", ["Starting and managing a business venture", "Only studying mathematics", "Repairing computers", "Creating databases"], 0, "Entrepreneurship involves creating and managing business opportunities."),
        ("Who is an entrepreneur?", ["A person who starts a business", "A computer program", "A database administrator only", "A customer only"], 0, "An entrepreneur organizes resources to create a business."),
        ("What is a business plan?", ["A document describing business goals and strategies", "A programming language", "A computer virus", "A network cable"], 0, "A business plan explains objectives, operations, and finances."),
        ("What is market research?", ["Collecting information about customers and competitors", "Writing source code", "Installing software", "Creating passwords"], 0, "Market research helps understand customers and market conditions."),
        ("What is innovation?", ["Introducing a new idea or improvement", "Repeating mistakes", "Deleting information", "Avoiding change"], 0, "Innovation introduces new or improved products, services, or processes.")
    ],

    "Elective Course": [
        ("What is an elective course?", ["A course chosen from available options", "A compulsory course only", "A university building", "A programming error"], 0, "An elective allows students to choose a subject based on their interests."),
        ("Why do students choose electives?", ["To study areas of interest", "To avoid all learning", "To delete subjects", "To replace every course"], 0, "Electives help students explore specialized areas."),
        ("What is a course prerequisite?", ["A requirement that must be completed before another course", "A final certificate", "A computer device", "A type of software"], 0, "A prerequisite is required before enrolling in a particular course."),
        ("What is a credit hour?", ["A unit used to measure academic workload", "A computer storage unit", "A programming language", "A network protocol"], 0, "Credit hours represent the academic value or workload of a course."),
        ("What is an academic syllabus?", ["A document outlining course topics and requirements", "A database table", "A computer virus", "A hardware component"], 0, "A syllabus explains course content, objectives, and assessment.")
    ]
}

for subject, question_list in semester_8.items():
    questions_collection.delete_many({"subject": subject})

    questions = []

    for question, options, answer_index, explanation in question_list:
        questions.append({
            "subject": subject,
            "question": question,
            "options": options,
            "answer": options[answer_index],
            "explanation": explanation
        })

    questions_collection.insert_many(questions)

    print(f"{subject}: {len(questions)} questions added")

print("Semester 8 completed!")
