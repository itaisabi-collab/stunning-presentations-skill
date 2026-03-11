# Claude Code Guide: Stunning Presentations

Quick reference for Claude Code when building presentations.

## Before You Start

**ALWAYS:**
1. Read `SKILL.md` in this folder
2. Research real content (use `web_search`)
3. Never make up facts

## Quick Commands

### Create Presentation
```bash
# 1. Research
web_search "topic name recipe/guide/tutorial"
web_search "topic name tips best practices"

# 2. Create HTML file
# Use template from SKILL.md

# 3. Test locally
start index.html
# OR
python -m http.server 8000

# 4. Deploy
cd project-folder
git init
git add index.html
git commit -m "Initial presentation"
gh repo create presentation-name --public --source=. --push
gh api repos/USERNAME/REPO/pages -X POST -f source[branch]=master -f source[path]=/
```

### If Git Push Fails
```powershell
$content = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes((Get-Content "index.html" -Raw)))
gh api repos/USERNAME/REPO/contents/index.html -X PUT -f message="Update" -f content="$content" -f branch=master
```

## Testing Checklist

**BEFORE deployment:**
- [ ] DevTools → Device Mode (iPhone 14 Pro)
- [ ] Scroll up/down works
- [ ] Swipe left/right navigates
- [ ] Tap left/right navigates
- [ ] Text readable on mobile

**Common Fixes:**
- Can't scroll? → `overflow-y: auto` on `.slide`
- Swipe conflicts with scroll? → Check `touchDiffX > touchDiffY`
- Content cut off? → Increase bottom padding (120px)

## Template Checklist

**CSS Must-Haves:**
```css
body {
  overflow-x: hidden;
  overflow-y: auto; /* NOT hidden! */
}

.slide {
  min-height: 100%; /* NOT fixed height! */
  overflow-y: auto;
  padding: 80px 40px 120px 40px; /* Bottom padding for dots */
}
```

**JavaScript Must-Haves:**
```javascript
// 1. Click navigation
document.addEventListener('click', (e) => {
  if (e.target.classList.contains('dot')) return;
  // ... left/right logic
});

// 2. Touch with scroll detection
let touchStartX = 0, touchStartY = 0;
// ... compare X vs Y diff
```

## Color Themes

**Food/Warm:**
```css
--primary: #7CB342;
--accent: #FFC107;
--background: #1a2e1a;
```

**Luxury:**
```css
--primary: #D4AF37;
--accent: #F5E6D3;
--background: #1a1200;
```

**Tech:**
```css
--primary: #2997ff;
--accent: #64d2ff;
--background: #0a1628;
```

## Output Format

**Always provide:**
1. Live URL: `https://username.github.io/repo/`
2. What's in the presentation (X slides, topics)
3. How to navigate (click, swipe, arrows)

## Common Mistakes to Avoid

❌ Skip research → make up facts
❌ Use `overflow: hidden` on body
❌ Fixed height on `.slide`
❌ No mobile testing
❌ Give up if git push fails
❌ Forget dots click handler

✅ Research first
✅ Allow vertical scroll
✅ Use `min-height` on slides
✅ Test mobile before deploy
✅ Use API fallback for deployment
✅ Stop propagation on dots

## Example Flow

```bash
# User: "Create presentation about Italian pasta carbonara"

# 1. Research
web_search "authentic carbonara recipe Italian"
web_search "carbonara history origin"

# 2. Create index.html with 8 slides:
#    - Title
#    - Why it's special
#    - Ingredients
#    - Technique (egg tempering)
#    - Step by step
#    - Common mistakes
#    - Tips
#    - Enjoy!

# 3. Test
start index.html
# Check mobile in DevTools

# 4. Deploy
cd carbonara
git init
git add index.html
git commit -m "Carbonara presentation"
gh repo create carbonara-pres --public --source=. --push
gh api repos/itaisabi-collab/carbonara-pres/pages -X POST -f source[branch]=master -f source[path]=/

# 5. Output
"Your presentation is ready! 🍝
https://itaisabi-collab.github.io/carbonara-pres/
8 slides covering authentic technique, ingredients, and common mistakes.
Navigate: Click, Swipe, or Arrow keys."
```

---

**Remember:** Real content, mobile-first testing, smooth deployment. These are non-negotiable.
