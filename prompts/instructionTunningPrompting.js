export default async function ({vars}) {
    const examples = JSON.parse(vars.examples); // Array of { input: string, output: string }
    const actualInput = vars.actualInput;

    if (!Array.isArray(examples)) {
        throw new Error("Expected 'examples' array in vars");
    }

    if (!actualInput) {
        throw new Error("Missing 'actualInput' in test vars");
    }

    let promptString = `Instruktion:\n`;
    promptString += `Lies die vollständigen kieferorthopädischen Patientendaten und extrahiere die zugehörige Problemliste.\n`;
    promptString += `Nur Probleme aufnehmen, die im Text erwähnt oder stark angedeutet werden.\n`;
    promptString += `Probleme nach klinischer Relevanz vom wichtigsten zum unwichtigsten ordnen.\n`;
    promptString += `Medizinische/orthodontische Terminologie verwenden.\n`;
    promptString += `Nur die Rangliste ausgeben.\n\n`;

    examples.forEach((example, index) => {
        promptString += `Beispiel ${index + 1}:\n`;
        promptString += `Anamnese: ${example.input}\n`;
        promptString += `Problemliste: ${example.output}\n\n`;
    });

    promptString += `Erstelle jetzt die Problemliste für diese Anamnese: ${actualInput}\nProblemliste:`;
    promptString += `Die Antwort muss auf deutsch formuliert sein.`;

    return promptString;
}
