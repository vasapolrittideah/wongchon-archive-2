#!/bin/bash
set -euo pipefail
printf '# Shop page\n\nOpen index.html in a browser.\n' > README.md
printf '<!doctype html>\n<html lang="en">\n<head>\n  <title>Shop</title>\n  <link rel="stylesheet" href="style.css">\n</head>\n<body>\n  <ul class="products">\n    <li>Tea</li>\n    <li>Coffee</li>\n    <li>Cake</li>\n  </ul>\n  <button class="buy">Buy</button>\n</body>\n</html>\n' > index.html
printf '.products {\n  list-style: none;\n}\n\n.buy {\n  background: gray;\n}\n' > style.css
