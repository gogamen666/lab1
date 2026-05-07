# Git workflow log

This is the exact command sequence required by the lab (slides 7–13).
Run it in a fresh, empty directory.  Lines starting with `#` are comments.

## 1. Create repository
```bash
mkdir lab1
cd lab1
git init
```

## 2. Initial commit
```bash
# put any starter file there, e.g. app.py
git add app.py
git commit -m "Add initial implementation"
```

## 3. Show commit history
```bash
git log
git diff
git status
```

## 4. Create a branch and add two commits to it
```bash
git checkout -b fix_feature_1
git branch -a

# commit #1 on the branch
echo "# bugfix part 1" >> app.py
git add app.py
git commit -m "fix: handle empty frame"

# commit #2 on the branch
echo "# bugfix part 2" >> app.py
git add app.py
git commit -m "fix: log only state transitions"
```

## 5. Remove the last commit (keep changes staged)
```bash
git reset --soft HEAD~1
```

## 6. Merge the branch back into main
```bash
git checkout main
git merge fix_feature_1
```

## 7. (Optional) Configure a merge tool for conflict resolution
```bash
git config --global merge.tool meld
git config --global mergetool.meld.path "/usr/bin/meld"
git config --global mergetool.prompt false

# trigger only when conflicts actually occur
git mergetool
```

## 8. (Optional) Stash temporary changes
```bash
git stash
git checkout main
git stash apply
```

---

## Expected `git log --oneline --graph --all` after the workflow

```
*   <hash> Merge branch 'fix_feature_1'
|\
| * <hash> fix: handle empty frame
|/
* <hash> Add initial implementation
```
