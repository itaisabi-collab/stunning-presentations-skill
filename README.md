# Stunning Presentations Skill

Create visually impressive Apple-style web presentations with smooth animations and professional layouts.

## 🚀 What This Does

Transform any topic into a stunning web presentation:
- Research real, verified content
- Generate HTML with Apple-style design
- Auto-deploy to GitHub Pages
- Mobile-first with perfect UX

## ✨ Key Features

✅ **Real Content** - Always research before creating  
✅ **Mobile-First** - Scroll detection + swipe navigation  
✅ **Fallback Deployment** - Git push OR GitHub API  
✅ **Pre-Deploy Testing** - DevTools emulation checklist  
✅ **Professional Design** - Smooth animations, clean typography

## 📖 Files

- **`SKILL.md`** - Complete skill documentation (main reference)
- **`CLAUDE.md`** - Quick guide for Claude Code
- **`references/`** - Design styles, color themes, image prompts
- **`scripts/`** - Helper scripts

## 🎯 Quick Start

```bash
# 1. Research
web_search "topic authentic recipe/guide"

# 2. Create presentation (use SKILL.md template)

# 3. Test locally
start index.html
# DevTools → Device Mode (iPhone)

# 4. Deploy
gh repo create my-pres --public --source=. --push
gh api repos/USER/REPO/pages -X POST -f source[branch]=master -f source[path]=/
```

## 📱 Mobile UX Checklist

- [ ] Vertical scroll works on long slides
- [ ] Horizontal swipe navigates
- [ ] Tap left/right navigates
- [ ] Text readable on small screens
- [ ] No content cut off

## 🎨 Use Cases

- Product showcases
- Recipes and cooking guides
- Service presentations
- Educational content
- Portfolio pieces

## 🔗 Live Example

See: [Pita Avocado Egg Presentation](https://itaisabi-collab.github.io/pita-avocado-egg/)

## 📝 Updates (2026-03-11)

**Enhanced with:**
- Mobile-first testing workflow
- Scroll vs swipe detection
- Fallback deployment (GitHub API)
- Pre-deploy testing checklist
- CLAUDE.md quick reference

## 🤖 For AI Assistants

**Before creating a presentation:**
1. Read `SKILL.md` completely
2. Research real content (never make up facts!)
3. Use mobile-first template
4. Test locally before deploying
5. Use fallback deployment if git push fails

**Critical files to read:**
- `SKILL.md` - Main documentation
- `CLAUDE.md` - Quick reference for Claude Code

---

**Maintainer:** Itai Sabi (@itai_sabi)  
**Last Updated:** 2026-03-11  
**Version:** 2.0 (Mobile-First Enhanced)
