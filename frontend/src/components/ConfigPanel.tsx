import type { NameGenerationConfig, DomainConfig, SearchConfig } from '../types';

interface Props {
  nameConfig: NameGenerationConfig;
  domainConfig: DomainConfig;
  searchConfig: SearchConfig;
  onNameConfigChange: (config: NameGenerationConfig) => void;
  onDomainConfigChange: (config: DomainConfig) => void;
  onSearchConfigChange: (config: SearchConfig) => void;
}

const AVAILABLE_EXTENSIONS = ['.com', '.io', '.co', '.ai', '.app', '.dev', '.tech', '.xyz'];

export function ConfigPanel({
  nameConfig,
  domainConfig,
  searchConfig,
  onNameConfigChange,
  onDomainConfigChange,
  onSearchConfigChange,
}: Props) {
  const handleExtensionToggle = (ext: string) => {
    const newExtensions = domainConfig.extensions.includes(ext)
      ? domainConfig.extensions.filter((e) => e !== ext)
      : [...domainConfig.extensions, ext];
    onDomainConfigChange({ ...domainConfig, extensions: newExtensions });
  };

  return (
    <div className="config-panel">
      <h2>Configuration</h2>

      <div className="config-section">
        <h3>Name Generation</h3>

        <div className="config-row">
          <label>Syllables</label>
          <div className="range-inputs">
            <input
              type="number"
              min={1}
              max={6}
              value={nameConfig.min_syllables}
              onChange={(e) =>
                onNameConfigChange({
                  ...nameConfig,
                  min_syllables: parseInt(e.target.value) || 1,
                })
              }
            />
            <span>to</span>
            <input
              type="number"
              min={1}
              max={6}
              value={nameConfig.max_syllables}
              onChange={(e) =>
                onNameConfigChange({
                  ...nameConfig,
                  max_syllables: parseInt(e.target.value) || 6,
                })
              }
            />
          </div>
        </div>

        <div className="config-row">
          <label>Length (characters)</label>
          <div className="range-inputs">
            <input
              type="number"
              min={3}
              max={20}
              value={nameConfig.min_length}
              onChange={(e) =>
                onNameConfigChange({
                  ...nameConfig,
                  min_length: parseInt(e.target.value) || 3,
                })
              }
            />
            <span>to</span>
            <input
              type="number"
              min={3}
              max={20}
              value={nameConfig.max_length}
              onChange={(e) =>
                onNameConfigChange({
                  ...nameConfig,
                  max_length: parseInt(e.target.value) || 20,
                })
              }
            />
          </div>
        </div>

        <div className="config-row">
          <label>
            <input
              type="checkbox"
              checked={nameConfig.include_gibberish}
              onChange={(e) =>
                onNameConfigChange({
                  ...nameConfig,
                  include_gibberish: e.target.checked,
                })
              }
            />
            Include creative made-up words
          </label>
        </div>

        {nameConfig.include_gibberish && (
          <div className="config-row">
            <label>Style</label>
            <select
              value={nameConfig.gibberish_style || 'professional'}
              onChange={(e) =>
                onNameConfigChange({
                  ...nameConfig,
                  gibberish_style: e.target.value as 'playful' | 'professional' | 'tech-y',
                })
              }
            >
              <option value="professional">Professional</option>
              <option value="playful">Playful</option>
              <option value="tech-y">Tech-y</option>
            </select>
          </div>
        )}
      </div>

      <div className="config-section">
        <h3>Domain Settings</h3>

        <div className="config-row">
          <label>Extensions</label>
          <div className="extensions-grid">
            {AVAILABLE_EXTENSIONS.map((ext) => (
              <label key={ext} className="extension-checkbox">
                <input
                  type="checkbox"
                  checked={domainConfig.extensions.includes(ext)}
                  onChange={() => handleExtensionToggle(ext)}
                />
                {ext}
              </label>
            ))}
          </div>
        </div>

        <div className="config-row">
          <label>Max Price: ${domainConfig.max_price}</label>
          <input
            type="range"
            min={0}
            max={100}
            value={domainConfig.max_price}
            onChange={(e) =>
              onDomainConfigChange({
                ...domainConfig,
                max_price: parseInt(e.target.value),
              })
            }
          />
        </div>
      </div>

      <div className="config-section">
        <h3>Search Settings</h3>

        <div className="config-row">
          <label>Search Limit</label>
          <input
            type="number"
            min={1}
            max={50}
            value={searchConfig.limit}
            onChange={(e) =>
              onSearchConfigChange({
                ...searchConfig,
                limit: parseInt(e.target.value) || 10,
              })
            }
          />
        </div>

        <div className="config-row">
          <label>Similarity Threshold: {searchConfig.similarity_threshold.toFixed(2)}</label>
          <input
            type="range"
            min={0}
            max={100}
            value={searchConfig.similarity_threshold * 100}
            onChange={(e) =>
              onSearchConfigChange({
                ...searchConfig,
                similarity_threshold: parseInt(e.target.value) / 100,
              })
            }
          />
        </div>
      </div>
    </div>
  );
}
