1. Which issues were the easiest to fix, and which were the hardest? Why?

Easiest fixes:
The simplest issues were style-related — such as adding blank lines, renaming functions to follow snake_case, and adding short docstrings. These were clearly pointed out by Flake8 and Pylint, and only required quick formatting or renaming.

Hardest fixes:
The trickier ones involved logic and structure, like removing the global statement and the mutable default argument (logs=[]). These required rethinking how data was passed between functions to avoid side effects. Replacing eval() and handling exceptions properly also needed careful changes to avoid breaking functionality.


2. Did the static analysis tools report any false positives? If so, describe one example.

There were no major false positives, but one minor case was Pylint warning about the global statement — technically, it’s not a bug, but a design concern. The code still worked correctly, but the warning encouraged me to improve the design by passing data explicitly instead of using global variables.


3. How would you integrate static analysis tools into your actual software development workflow?

I would integrate Pylint, Flake8, and Bandit into a Continuous Integration (CI) pipeline using GitHub Actions.

Each time code is pushed or a pull request is opened, these tools would automatically run and block merging if critical issues are found.

During development, I’d also use a pre-commit hook so the analyzers run locally before every commit — ensuring code stays clean from the start.


4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?

The code became cleaner and easier to read with proper naming, consistent spacing, and clear docstrings.

Using with open() made file handling safer and more reliable.

Removing eval() and specific exception handling improved security and robustness.

The final result was code that not only runs correctly but also follows Pythonic best practices, is more maintainable, and scored a perfect 10/10 from Pylint