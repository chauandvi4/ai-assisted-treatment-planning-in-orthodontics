import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const anamnesisDir = path.join(__dirname, 'extracted_anamnesis_markdown');
const problemsListDir = path.join(__dirname, 'extracted_problems_list');

function getMarkdownFiles(dir) {
  return fs.readdirSync(dir).filter(file => file.endsWith('.md'));
}

function readFileContent(dir, filename) {
  const filePath = path.join(dir, filename);
  return fs.existsSync(filePath) ? fs.readFileSync(filePath, 'utf-8') : null;
}

export default function (varName, prompt, otherVars) {
  if (varName !== 'examples') {
    return { output: null };
  }

  const result = [];
  const inputFiles = getMarkdownFiles(anamnesisDir);

  inputFiles.forEach(file => {
    const input = readFileContent(anamnesisDir, file);
    const output = readFileContent(problemsListDir, file);

    if (input !== null && output !== null) {
      result.push({ input, output });
    }
  });

  return {
    output: JSON.stringify(result) 
  };
}

