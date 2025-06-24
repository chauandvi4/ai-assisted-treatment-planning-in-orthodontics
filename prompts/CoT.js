export default async function ({vars}) {
    const examples = JSON.parse(vars.examples); // Array of { input: string, output: string }
    const actualInput = vars.actualInput;

    if (!Array.isArray(examples)) {
        throw new Error("Expected 'examples' array in vars");
    }

    if (!actualInput) {
        throw new Error("Missing 'actualInput' in test vars");
    }

    let promptString = `Analysiere die Anamnese Schritt für Schritt.\n`;
    promptString += `Für jeden Abschnitt:\n`;
    promptString += `1. Gib eine kurze Zusammenfassung des Befunds.\n`;
    promptString += `2. Prüfe, ob er auf ein kieferorthopädisch relevantes Problem hindeutet.\n`;
    promptString += `3. Wenn ja, beschreibe das Problem klar und spezifisch.\n`;
    promptString += `Wiederhole das für alle Abschnitte und gib am Ende eine vollständige Problemliste aus.\n\n`;

    examples.forEach((example, index) => {
        promptString += `Beispiel ${index + 1}:\n`;
        promptString += `Anamnese: ${example.input}\n`;
        promptString += `Problemliste: ${example.output}\n\n`;
    });

    promptString += `Erstelle jetzt die Problemliste für diese Anamnese: ${actualInput}\nProblemliste:`;
    promptString += `Die Antwort muss auf deutsch formuliert sein.`;

    return promptString;
}