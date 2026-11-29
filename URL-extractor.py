"""[url_extractor.py] scans any messy paragraph, email, or webpage text whatever you paste in,
it pulls out every website link like (http://, https://) without any duplicates, 
and lists the clean website domain names with their links(like github.com or any other URL's)."""


import re

def extract_urls(text):
  pattern = (
      r"(?:https?://|www\.)[^\s<>\"')\]}]+|"
      r"\b[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)*\.(?:com|org|edu|gov|net|io|in|app|co|ai)(?:/[^\s<>\"')\]}]*)?"
  )
  urls = list(dict.fromkeys(re.findall(pattern, text)))
  domains = list(
      dict.fromkeys(
          re.sub(r"^(?:https?://)?(?:www\.)?", "", u).split("/")[0].lower()
          for u in urls
      )
  )
  return urls, domains

def main():
  print("paste text containing links (press enter twice to scan):")
  lines = []
  while True:
    line = input()
    if line == "":
      break
    lines.append(line)

  urls, domains = extract_urls("\n".join(lines))
  print(f"\nfound {len(urls)} unique URL(s):")
  for u in urls:
    print(" -", u)

  print(f"\nunique domain(s) ({len(domains)}):")
  for d in domains:
    print(" -", d)

if __name__ == "__main__":
  main()
