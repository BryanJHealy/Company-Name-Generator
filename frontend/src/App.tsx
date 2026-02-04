import { useState } from 'react';
import { CompanyInfoForm } from './components/CompanyInfoForm';
import { WordRootEditor } from './components/WordRootEditor';
import { ConfigPanel } from './components/ConfigPanel';
import { NameList } from './components/NameList';
import {
  useGenerateRoots,
  useGenerateNames,
  useCheckDomains,
  useSearchCompanies,
} from './hooks/useApi';
import type {
  CompanyInput,
  WordRoot,
  NameGenerationConfig,
  DomainConfig,
  SearchConfig,
  CandidateName,
} from './types';
import './App.css';

type Step = 'input' | 'roots' | 'names';

function App() {
  const [step, setStep] = useState<Step>('input');
  const [companyInput, setCompanyInput] = useState<CompanyInput | null>(null);
  const [roots, setRoots] = useState<WordRoot[]>([]);
  const [candidates, setCandidates] = useState<CandidateName[]>([]);

  const [nameConfig, setNameConfig] = useState<NameGenerationConfig>({
    min_syllables: 2,
    max_syllables: 4,
    min_length: 4,
    max_length: 12,
    include_gibberish: false,
    gibberish_style: 'professional',
  });

  const [domainConfig, setDomainConfig] = useState<DomainConfig>({
    extensions: ['.com', '.io'],
    max_price: 50,
  });

  const [searchConfig, setSearchConfig] = useState<SearchConfig>({
    limit: 10,
    similarity_threshold: 0.7,
  });

  const { loading: rootsLoading, error: rootsError, generateRoots } = useGenerateRoots();
  const { loading: namesLoading, error: namesError, generateNames } = useGenerateNames();
  const { loading: domainsLoading, error: domainsError, checkDomains } = useCheckDomains();
  const { loading: searchLoading, error: searchError, searchCompanies } = useSearchCompanies();

  const handleCompanySubmit = async (input: CompanyInput) => {
    setCompanyInput(input);
    try {
      const generatedRoots = await generateRoots(input);
      setRoots(generatedRoots);
      setStep('roots');
    } catch {
      // Error is handled by the hook
    }
  };

  const handleGenerateNames = async () => {
    try {
      const names = await generateNames(roots, nameConfig);
      const initialCandidates: CandidateName[] = names.map((name: string) => ({
        name,
        domains: [],
        existing_companies: [],
        searched: false,
      }));
      setCandidates(initialCandidates);
      setStep('names');

      // Automatically check domains
      const domainResults = await checkDomains(names, domainConfig.extensions);
      setCandidates((prev) =>
        prev.map((candidate) => {
          const result = domainResults.find(
            (r: { name: string }) => r.name.toLowerCase() === candidate.name.toLowerCase()
          );
          return result ? { ...candidate, domains: result.domains } : candidate;
        })
      );
    } catch {
      // Error is handled by the hook
    }
  };

  const handleSearchCompanies = async () => {
    if (!companyInput) return;

    const namesToSearch = candidates
      .slice(0, searchConfig.limit)
      .map((c) => c.name);

    try {
      const results = await searchCompanies(namesToSearch, companyInput, searchConfig.limit);
      setCandidates((prev) =>
        prev.map((candidate) => {
          const result = results.find(
            (r: { name: string }) => r.name.toLowerCase() === candidate.name.toLowerCase()
          );
          if (result) {
            return {
              ...candidate,
              similarity_score: result.similarity_score,
              existing_companies: result.existing_companies,
              searched: true,
            };
          }
          return candidate;
        })
      );
    } catch {
      // Error is handled by the hook
    }
  };

  const handleBack = () => {
    if (step === 'names') {
      setStep('roots');
    } else if (step === 'roots') {
      setStep('input');
    }
  };

  const error = rootsError || namesError || domainsError || searchError;

  return (
    <div className="app">
      <header>
        <h1>Company Name Generator</h1>
        <p>Generate unique company names, check domain availability, and find similar companies</p>
      </header>

      {error && <div className="error-banner">{error}</div>}

      <main>
        {step !== 'input' && (
          <button type="button" onClick={handleBack} className="btn-back">
            &larr; Back
          </button>
        )}

        <div className="main-content">
          {step === 'input' && (
            <CompanyInfoForm onSubmit={handleCompanySubmit} loading={rootsLoading} />
          )}

          {step === 'roots' && (
            <>
              <ConfigPanel
                nameConfig={nameConfig}
                domainConfig={domainConfig}
                searchConfig={searchConfig}
                onNameConfigChange={setNameConfig}
                onDomainConfigChange={setDomainConfig}
                onSearchConfigChange={setSearchConfig}
              />
              <WordRootEditor
                roots={roots}
                onRootsChange={setRoots}
                onGenerateNames={handleGenerateNames}
                loading={namesLoading}
              />
            </>
          )}

          {step === 'names' && (
            <>
              <ConfigPanel
                nameConfig={nameConfig}
                domainConfig={domainConfig}
                searchConfig={searchConfig}
                onNameConfigChange={setNameConfig}
                onDomainConfigChange={setDomainConfig}
                onSearchConfigChange={setSearchConfig}
              />
              <NameList
                names={candidates}
                maxPrice={domainConfig.max_price}
                similarityThreshold={searchConfig.similarity_threshold}
                onSearchCompanies={handleSearchCompanies}
                searchLoading={searchLoading}
                domainsLoading={domainsLoading}
              />
            </>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;
