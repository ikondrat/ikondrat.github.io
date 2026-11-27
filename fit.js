// Sizes the CV so that all of it fits one browser window without scrolling.
//
// It tries 1 to 3 columns, finds the largest text size that fits for each,
// and keeps the most readable result. If even the smallest allowed text does
// not fit (phones, small windows), it leaves the normal scrolling layout.
// The layout itself is in cv.css, under "One-screen layout".
(function () {
  const MIN_TEXT = 11.5; // px, the text size of the PDF. Below this the page scrolls instead.
  const MAX_TEXT = 20; // px
  const STEP = 0.25; // px
  const MIN_COLUMN_WIDTH = 340; // px
  const MAX_COLUMNS = 3;

  const root = document.documentElement;

  function fitsWindow() {
    return root.scrollHeight <= window.innerHeight && root.scrollWidth <= window.innerWidth;
  }

  function setLayout(columns, textSize) {
    root.style.setProperty('--cols', columns);
    root.style.setProperty('--f', textSize + 'px');
  }

  // Largest text size that fits with this many columns, or 0 if none does.
  function largestTextSize(columns) {
    setLayout(columns, MIN_TEXT);
    if (!fitsWindow()) return 0;
    setLayout(columns, MAX_TEXT);
    if (fitsWindow()) return MAX_TEXT;

    let fits = MIN_TEXT;
    let tooBig = MAX_TEXT;
    while (tooBig - fits > STEP) {
      const middle = (fits + tooBig) / 2;
      setLayout(columns, middle);
      if (fitsWindow()) fits = middle;
      else tooBig = middle;
    }
    return fits;
  }

  function fit() {
    root.classList.add('fit');
    let best = { columns: 0, textSize: 0 };
    for (let columns = 1; columns <= MAX_COLUMNS; columns++) {
      if (columns > 1 && window.innerWidth / columns < MIN_COLUMN_WIDTH) break;
      const textSize = largestTextSize(columns);
      // On a tie, more columns win: shorter lines are easier to read.
      if (textSize > 0 && textSize >= best.textSize) best = { columns, textSize };
    }
    if (best.textSize === 0) {
      root.classList.remove('fit');
      root.style.removeProperty('--cols');
      root.style.removeProperty('--f');
      return;
    }
    setLayout(best.columns, best.textSize);
  }

  let pending = 0;
  function scheduleFit() {
    cancelAnimationFrame(pending);
    pending = requestAnimationFrame(fit);
  }

  fit();
  document.fonts.ready.then(fit);
  window.addEventListener('resize', scheduleFit);
})();
