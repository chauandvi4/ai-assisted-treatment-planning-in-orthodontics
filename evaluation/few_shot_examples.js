import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Few-shot pairs: data/few_shot/anamnesis/<name>.md is paired with data/few_shot/problem_lists/<name>.md
const fewShotDir = path.join(__dirname, '..', 'data', 'few_shot');
const anamnesisDir = path.join(fewShotDir, 'anamnesis');
const problemsListDir = path.join(fewShotDir, 'problem_lists');

function getMarkdownFiles(dir) {
  return fs.readdirSync(dir).filter(file => file.endsWith('.md'));
}

function readFileContent(dir, filename) {
  const filePath = path.join(dir, filename);
  return fs.existsSync(filePath) ? fs.readFileSync(filePath, 'utf-8') : null;
}

export default function (varName) {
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

