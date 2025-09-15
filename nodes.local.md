## create py venv and run the app
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt

# run the app
streamlit run app/main.py


## git usage
# stage your new files
git add .gitignore README.md
git add . or git add -A # to add all the tracked files

# commit with a message
git commit -m "chore: add README and .gitignore"

# check current branch name (usually 'main')
git branch --show-current

# first push (sets upstream so future 'git push' works)
git push -u origin main    # use 'master' if that’s your branch

# first git push after creating repo
git push -u origin main   # sets upstream so future `git push`/`pull` just work

# created notes.local.md file that it's not .ignore and not pushed to remote repo
echo "notes.local.md" >> .git/info/exclude
git check-ignore -v notes.local.md
>> to remove ~/.git/info/exclude and remote the line

# check if a file/folder is on .gitignore file
git check-ignore -v .venv/bin/python

## git commit comments 
feat: a new user-facing feature
fix: a bug fix
docs: docs-only changes
style: formatting, no logic changes
refactor: code change that isn’t a feature or fix
perf: performance improvements
test: adding or fixing tests
build: build system or deps
ci: CI config/scripts
chore: maintenance tasks (e.g., bumping deps, adding .gitignore, repo housekeeping)
revert: revert a previous commit

# upgrade pip
python -m pip install --upgrade pip