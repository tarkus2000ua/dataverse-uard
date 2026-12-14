import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.text.MessageFormat;
import java.util.Locale;
import java.util.Properties;
import java.util.regex.Pattern;

/** Run with: java scripts/customization/tests/UkrainianMessageFormatCheck.java [bundle]. */
class UkrainianMessageFormatCheck {
    public static void main(String[] args) throws Exception {
        Path path = Path.of(args.length == 0 ? "customization/lang/Bundle_ua.properties" : args[0]);
        Properties bundle = new Properties();
        try (var reader = Files.newBufferedReader(path, StandardCharsets.UTF_8)) {
            bundle.load(reader);
        }
        Pattern parameter = Pattern.compile("\\{(\\d+)\\}");
        Pattern singleQuote = Pattern.compile("(?<!')'(?!')");
        Object[] values = new Object[20];
        for (int i = 0; i < values.length; i++) values[i] = "ARGUMENT_" + i;
        int templates = 0;
        for (String key : bundle.stringPropertyNames()) {
            String value = bundle.getProperty(key);
            if (Pattern.compile("\\{\\d+").matcher(value).find()
                    && singleQuote.matcher(value).find()) {
                throw new AssertionError(key + ": unescaped MessageFormat apostrophe");
            }
            if (value.contains("''") && parameter.matcher(value).find()) {
                String expected = parameter.matcher(value.replace("''", "'")).replaceAll(
                    match -> values[Integer.parseInt(match.group(1))].toString());
                String actual = new MessageFormat(value, Locale.ROOT).format(values);
                if (!expected.equals(actual)) {
                    throw new AssertionError(key + ": incorrect apostrophe or parameter substitution\n" + actual);
                }
                templates++;
            }
            if (value.contains("Привіт")) throw new AssertionError(key + ": outdated greeting");
        }
        String[] greetings = {"contact.context.dataset.greeting.helloFirstLast",
            "notification.email.greeting", "notification.email.greeting.html",
            "notification.email.changeEmail", "notification.email.apiTokenGenerated",
            "notification.email.datasetWasMentioned"};
        for (String key : greetings) {
            if (!bundle.getProperty(key).startsWith("Вітаємо")) {
                throw new AssertionError(key + ": expected Вітаємо");
            }
        }
        if (templates < 50) throw new AssertionError("Missing apostrophe template coverage: " + templates);
        System.out.println("PASS: " + templates + " apostrophe templates and " + greetings.length + " greetings; "
            + bundle.size() + " keys loaded.");
    }
}
