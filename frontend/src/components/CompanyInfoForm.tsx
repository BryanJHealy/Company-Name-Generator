import { useState } from 'react';
import type { CompanyInput } from '../types';

interface Props {
  onSubmit: (input: CompanyInput) => void;
  loading: boolean;
}

export function CompanyInfoForm({ onSubmit, loading }: Props) {
  const [formData, setFormData] = useState<CompanyInput>({
    description: '',
    vision: '',
    target_markets: [],
    tech_stack: [],
    themes: [],
    associated_words: [],
    favorite_media: [],
    desired_perception: '',
  });

  const [tempInputs, setTempInputs] = useState({
    target_markets: '',
    tech_stack: '',
    themes: '',
    associated_words: '',
    favorite_media: '',
  });

  const handleTextChange = (
    field: 'description' | 'vision' | 'desired_perception',
    value: string
  ) => {
    setFormData((prev) => ({ ...prev, [field]: value }));
  };

  const handleArrayAdd = (
    field: keyof typeof tempInputs,
    e: React.KeyboardEvent<HTMLInputElement>
  ) => {
    if (e.key === 'Enter' && tempInputs[field].trim()) {
      e.preventDefault();
      const value = tempInputs[field].trim();
      setFormData((prev) => ({
        ...prev,
        [field]: [...(prev[field] || []), value],
      }));
      setTempInputs((prev) => ({ ...prev, [field]: '' }));
    }
  };

  const handleArrayRemove = (field: keyof typeof tempInputs, index: number) => {
    setFormData((prev) => ({
      ...prev,
      [field]: (prev[field] || []).filter((_, i) => i !== index),
    }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (formData.associated_words.length === 0) {
      alert('Please add at least one associated word');
      return;
    }
    onSubmit(formData);
  };

  const renderArrayField = (
    label: string,
    field: keyof typeof tempInputs,
    placeholder: string
  ) => (
    <div className="form-group">
      <label>{label}</label>
      <input
        type="text"
        placeholder={placeholder}
        value={tempInputs[field]}
        onChange={(e) =>
          setTempInputs((prev) => ({ ...prev, [field]: e.target.value }))
        }
        onKeyDown={(e) => handleArrayAdd(field, e)}
      />
      <div className="tags">
        {(formData[field] || []).map((item, index) => (
          <span key={index} className="tag">
            {item}
            <button
              type="button"
              onClick={() => handleArrayRemove(field, index)}
            >
              x
            </button>
          </span>
        ))}
      </div>
    </div>
  );

  return (
    <form onSubmit={handleSubmit} className="company-form">
      <h2>Company Information</h2>

      <div className="form-group">
        <label>Description</label>
        <textarea
          placeholder="Describe your company..."
          value={formData.description}
          onChange={(e) => handleTextChange('description', e.target.value)}
          rows={3}
        />
      </div>

      <div className="form-group">
        <label>Vision</label>
        <textarea
          placeholder="What's your company's vision?"
          value={formData.vision}
          onChange={(e) => handleTextChange('vision', e.target.value)}
          rows={2}
        />
      </div>

      {renderArrayField(
        'Target Markets',
        'target_markets',
        'Press Enter to add (e.g., enterprise, startups)'
      )}

      {renderArrayField(
        'Tech Stack',
        'tech_stack',
        'Press Enter to add (e.g., Python, React)'
      )}

      {renderArrayField(
        'Themes',
        'themes',
        'Press Enter to add (e.g., innovation, simplicity)'
      )}

      {renderArrayField(
        'Associated Words *',
        'associated_words',
        'Press Enter to add (at least one required)'
      )}

      {renderArrayField(
        'Favorite Media',
        'favorite_media',
        'Press Enter to add (e.g., Iron Man, The Matrix)'
      )}

      <div className="form-group">
        <label>Desired Perception</label>
        <input
          type="text"
          placeholder="How do you want to be perceived? (e.g., innovative, reliable)"
          value={formData.desired_perception}
          onChange={(e) => handleTextChange('desired_perception', e.target.value)}
        />
      </div>

      <button type="submit" disabled={loading} className="btn-primary">
        {loading ? 'Generating Roots...' : 'Generate Word Roots'}
      </button>
    </form>
  );
}
