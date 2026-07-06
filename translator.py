from deep_translator import GoogleTranslator

LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)

def translate_text(text, source_lang, target_lang):

    try:

        if source_lang == "auto":
            translator = GoogleTranslator(
                source="auto",
                target=target_lang
            )
        else:
            translator = GoogleTranslator(
                source=source_lang,
                target=target_lang
            )

        return translator.translate(text)

    except Exception as e:
        return f"Error: {e}"