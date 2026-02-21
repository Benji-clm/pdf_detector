import wikipediaapi


def get_wikipedia_page(name):
    # Proper user agent — REQUIRED
    wiki = wikipediaapi.Wikipedia(
        user_agent="PScore/1.0 (belojom132@bitoini.com)", language="en"
    )

    page = wiki.page(name)

    if not page.exists():
        return None

    # return {
    #     "title": page.title,
    #     # "url": page.fullurl,
    #     "summary": page.summary[:1000],  # first 1000 chars
    # }
    return f"{page.title} - {page.text}"


if __name__ == "__main__":
    import sys

    name = str(sys.argv[1])

    # comp = "pedophilia, in conventional usage, a psychosexual disorder, generally affecting adults, characterized by sexual interest in prepubescent children or attempts to engage in sexual acts with prepubescent children."
    comp = "pedophile"

    query = get_wikipedia_page(name)
    print(query)
    if "polish" in query.casefold():
        print("1.0")
