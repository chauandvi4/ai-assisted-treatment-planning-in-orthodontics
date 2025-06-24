export default async function ({vars}) {
    const examples = JSON.parse(vars.examples); // Array of { input: string, output: string }
    const actualInput = vars.actualInput;

    if (!Array.isArray(examples)) {
        throw new Error("Expected 'examples' array in vars");
    }

    if (!actualInput) {
        throw new Error("Missing 'actualInput' in test vars");
    }

    let promptString = `Extrahiere eine strukturierte Problemliste (Diagnosen, Anomalien und klinisch relevante Befunde) aus der folgenden kieferorthopädischen Anamnese.\n`;

    examples.forEach((example, index) => {
        promptString += `Beispiel ${index + 1}:\n`;
        promptString += `Anamnese: ${example.input}\n`;
        promptString += `Problemliste: ${example.output}\n\n`;
    });

    promptString += `Erstelle jetzt die Problemliste für diese Anamnese: ${actualInput}\nProblemliste:`;
    promptString += `Die Antwort muss auf deutsch formuliert sein.`;


    return promptString;
}