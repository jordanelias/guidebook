curl -sSL -m 60 -A 'Mozilla/5.0' "$1" -o "$2"; file "$2"; case "$(file -b "$2")" in PDF*) pdftotext -layout "$2" "$2.txt"; wc "$2.txt"; pdfinfo "$2" | grep Pages;; esac
