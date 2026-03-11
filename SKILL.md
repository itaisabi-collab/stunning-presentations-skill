---
name: stunning-presentations
description: Create visually stunning web presentations (HTML) in Apple-style. Use when the user wants to create impressive presentations about any topic - products, recipes, services, concepts. IMPORTANT - Always research real content first, never make up facts. Auto-deploys to GitHub Pages for instant online sharing.
---

# Stunning Presentations

Create visually impressive web presentations with smooth animations and professional layouts.

## ⚠️ CRITICAL RULES

1. **REAL CONTENT ONLY** - Always research facts before creating. Never make up information.
2. **TEST EVERYTHING** - Ensure scrolling, animations, and navigation work perfectly.
3. **AUTO-DEPLOY** - Automatically push to GitHub Pages and provide direct link.

## What This Skill Does

Transform any topic into a stunning web presentation:
- Research real, verified content about the topic
- Create Apple-style HTML presentations with smooth animations
- Deploy automatically to GitHub Pages
- Provide instant shareable link

## Complete Workflow

### Phase 1: Research (MANDATORY)
**Never skip this step!**

```bash
# Search for verified information
web_search "chocolate almond cake recipe authentic"
web_search "chocolate almond cake history origin"
web_search "chocolate almond cake baking tips"
```

**What to verify:**
- Facts and figures
- Recipes and measurements
- Historical information
- Best practices

### Phase 2: Content Creation
Based on research, create 6-8 slides:
1. Title slide with main topic
2. Problem/context
3. Solution/approach
4. Key ingredients/components
5. Process/steps
6. Result/benefit
7. Call to action

### Phase 3: HTML Generation
Use the Apple-style template with:
- Smooth fade-up animations
- Responsive design
- Touch/keyboard navigation
- Professional typography (Heebo font)
- **Mobile-first:** scrolling + swipe detection

### Phase 3.5: Local Testing (CRITICAL!)
**Before deployment, test locally:**

```bash
# Open in browser
start index.html

# Or Python server
python -m http.server 8000
# Visit: http://localhost:8000
```

**Test checklist:**
- [ ] Open DevTools → Device Emulation (iPhone/Android)
- [ ] Click left/right side of screen → navigates
- [ ] Swipe left/right → navigates
- [ ] Scroll up/down → works on long slides
- [ ] Arrow keys / Space → navigates
- [ ] Navigation dots → work
- [ ] All text is readable on mobile
- [ ] No content cut off at screen edges

**Fix common issues:**
- Text too small? Adjust `clamp()` values
- Can't scroll? Check `overflow-y: auto` on `.slide`
- Swipe not working? Verify touch event handlers
- Content cut off? Increase bottom padding (for nav dots)

### Phase 4: GitHub Deployment

**Method 1: Git Push (preferred)**
```bash
cd project-folder
git init
git add index.html
git commit -m "Initial presentation"
gh repo create presentation-name --public --source=. --push
```

**Method 2: GitHub API (fallback if git push fails)**
```powershell
$content = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes((Get-Content "index.html" -Raw)))
gh api repos/USERNAME/REPO/contents/index.html -X PUT -f message="Update presentation" -f content="$content" -f branch=master
```

**Enable GitHub Pages:**
```bash
gh api repos/USERNAME/REPO/pages -X POST -f source[branch]=master -f source[path]=/
```

**Result:** Live URL at `https://username.github.io/presentation-name/`

**Deployment timeout:** Max 15 seconds. If stuck, use API method.

## Quick Start Example

**User Request:** "צור לי מצגת על עוגת שוקולד שקדים"

**Step 1: Research**
```bash
web_search "chocolate almond cake authentic recipe"
web_search "chocolate almond cake baking tips"
```

**Step 2: Create HTML** (based on template in `references/`)

**Step 3: Deploy**
```bash
cd chocolate-almond-cake
git init
git add index.html
git commit -m "Chocolate almond cake presentation"
gh repo create chocolate-almond-cake --public --source=. --push
```

**Step 4: Share**
Send user: `https://username.github.io/chocolate-almond-cake/`

## Design Principles

**Apple-Style Aesthetics:**
- Smooth fade-up animations (700ms ease)
- Clean typography (Heebo font)
- Minimal text, maximum impact
- Dark backgrounds with accent colors
- Responsive design for all devices

**Navigation (ALWAYS include all of these):**
- ✅ Click left/right side of screen (most intuitive!)
- ✅ Arrow keys (← →) or Space
- ✅ Click navigation dots
- ✅ Touch swipe on mobile
- ✅ Tap left/right side on mobile

**UX Principle:** Users expect to click the screen to navigate. This should ALWAYS work!

**Content Structure:**
1. **Hook** - Grab attention immediately
2. **Problem** - What's the challenge?
3. **Solution** - Your unique approach
4. **Details** - Key components
5. **Process** - How it works
6. **Result** - The transformation
7. **CTA** - Clear next step

## Color Themes

Choose based on topic:

**Chocolate/Brown** (desserts, warm):
```css
--primary: #6B4423
--accent: #D4AF37
--background: #2C1810
```

**Gold/Cream** (luxury, premium):
```css
--primary: #D4AF37
--accent: #F5E6D3
--background: #1a1200
```

**Blue/Tech** (modern, tech):
```css
--primary: #2997ff
--accent: #64d2ff
--background: #0a1628
```

## HTML Template Structure

```html
<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Your Topic</title>
  <style>
    /* Apple-style animations and design */
    @keyframes fadeUp {
      from { opacity: 0; transform: translateY(35px); }
      to { opacity: 1; transform: translateY(0); }
    }
    
    /* CRITICAL: Mobile scrolling */
    body {
      overflow-x: hidden;
      overflow-y: auto; /* Allow vertical scroll */
    }
    
    .slide {
      position: absolute;
      width: 100%;
      min-height: 100%; /* Not fixed height! */
      overflow-y: auto; /* Scroll within slide if needed */
      padding: 80px 40px 120px 40px; /* Extra bottom padding for nav dots */
    }
    
    /* Full template in references/apple-template.html */
  </style>
</head>
<body>
  <div class="deck">
    <!-- Slides here -->
  </div>
  <script>
    // CRITICAL: Click navigation (left/right screen)
    document.addEventListener('click', (e) => {
      // Don't trigger if clicking dots
      if (e.target.classList.contains('dot')) return;
      
      const screenWidth = window.innerWidth;
      const clickX = e.clientX;
      
      if (clickX < screenWidth / 2) {
        prevSlide(); // Left side = previous
      } else {
        nextSlide(); // Right side = next
      }
    });
    
    // Prevent dots from triggering screen navigation
    dots.forEach((dot, index) => {
      dot.addEventListener('click', (e) => {
        e.stopPropagation();
        showSlide(index);
      });
    });
    
    // Touch navigation (IMPROVED: distinguish scroll from swipe)
    let touchStartX = 0;
    let touchStartY = 0;
    
    document.addEventListener('touchstart', (e) => {
      touchStartX = e.touches[0].clientX;
      touchStartY = e.touches[0].clientY;
    });
    
    document.addEventListener('touchend', (e) => {
      const touchEndX = e.changedTouches[0].clientX;
      const touchEndY = e.changedTouches[0].clientY;
      const touchDiffX = touchStartX - touchEndX;
      const touchDiffY = touchStartY - touchEndY;
      
      // Only handle horizontal swipes (not vertical scrolls)
      if (Math.abs(touchDiffX) > Math.abs(touchDiffY)) {
        if (Math.abs(touchDiffX) < 10) {
          // Tap (horizontal)
          const screenWidth = window.innerWidth;
          if (touchEndX < screenWidth / 2) {
            prevSlide();
          } else {
            nextSlide();
          }
        } else if (touchDiffX > 50) {
          nextSlide(); // Swipe left
        } else if (touchDiffX < -50) {
          prevSlide(); // Swipe right
        }
      }
      // Vertical swipes = natural scrolling (do nothing)
    });
  </script>
</body>
</html>
```

## Troubleshooting

**Animations not working:**
- Check `.reveal` classes are applied
- Ensure `.active` is on current slide
- Verify animation delays are staggered

**GitHub Pages not deploying:**
```bash
# Check repo settings
gh repo view --web
# Navigate to Settings → Pages
# Ensure source is set to main branch
```

**Navigation broken:**
- Test arrow keys
- Test touch swipe
- Check JavaScript console for errors

## Files

- `references/apple-template.html` - Base HTML template
- `references/color-themes.md` - Color palette examples
- `references/content-guidelines.md` - Writing effective copy

## Example: Full Workflow

```bash
# 1. Research
web_search "authentic italian tiramisu recipe"
web_search "tiramisu history origin"

# 2. Create presentation
# (manually edit HTML or use template)

# 3. Deploy
cd tiramisu-presentation
git init
git add index.html
git commit -m "Tiramisu presentation"
gh repo create tiramisu-pres --public --source=. --push

# 4. Share
# URL: https://yourusername.github.io/tiramisu-pres/
```

## Optional Enhancements

### QR Code Generation
Great for sharing in meetings or printing:

```bash
# After deployment, generate QR code
qrencode -o qr.png "https://username.github.io/presentation-name/"

# Send to user via WhatsApp/email
```

**Benefits:**
- Easy sharing in physical presentations
- Quick access on mobile devices
- Professional touch

### Analytics (Optional)
Track views with privacy-friendly Plausible:

```html
<!-- Add to <head> section -->
<script defer data-domain="yourdomain.com" 
        src="https://plausible.io/js/script.js"></script>
```

Or use Google Analytics / Vercel Analytics if needed.

## Best Practices

✅ **DO:**
- Research thoroughly before content creation
- **ALWAYS add click navigation (left/right screen)** - most intuitive!
- **Test on mobile BEFORE deploying** - use DevTools emulation
- Test scrolling on long slides
- Use smooth, subtle animations
- Keep text minimal and impactful
- Think about UX before coding
- Deploy to GitHub Pages for easy sharing
- Use fallback deployment method if git push fails

❌ **DON'T:**
- Make up facts or figures
- Overload slides with text
- Use jarring animations
- Skip testing phase
- Forget basic navigation (clicking screen!)
- Forget to test mobile scrolling
- Deploy without local testing
- Give up if git push fails (use API method)

**UX Rule:** If users can't figure out how to navigate in 2 seconds, you failed.

**Mobile Rule:** If users can't scroll when content is long, you failed.

## Success Checklist

Before sending to user:

**Content:**
- [ ] Researched and verified all content
- [ ] No made-up facts or figures
- [ ] 6-8 slides with clear flow

**Desktop Testing:**
- [ ] All animations work smoothly
- [ ] Click navigation works (left/right screen)
- [ ] Keyboard navigation works (arrows, space)
- [ ] Navigation dots work
- [ ] Text is readable

**Mobile Testing (CRITICAL!):**
- [ ] Tested with DevTools → Device Emulation (iPhone/Android)
- [ ] **Vertical scrolling works** on long slides
- [ ] **Horizontal swipe** navigates between slides
- [ ] **Tap left/right** navigates between slides
- [ ] Text is readable on small screens
- [ ] No content cut off at edges
- [ ] Navigation dots don't block content

**Deployment:**
- [ ] Deployed to GitHub Pages (git push OR API method)
- [ ] GitHub Pages enabled successfully
- [ ] Live URL works (https://username.github.io/repo/)
- [ ] Provided live URL to user

**Optional:**
- [ ] Generated QR code for easy sharing
- [ ] Analytics enabled (if requested)

---

**Remember:** Real content, smooth experience, instant online access. These are non-negotiable.
