import { useState } from 'react';
import type { WordRoot } from '../types';

interface Props {
  roots: WordRoot[];
  onRootsChange: (roots: WordRoot[]) => void;
  onGenerateNames: () => void;
  loading: boolean;
}

export function WordRootEditor({
  roots,
  onRootsChange,
  onGenerateNames,
  loading,
}: Props) {
  const [newRoot, setNewRoot] = useState<WordRoot>({
    word: '',
    meaning: '',
    origin: '',
  });

  const handleRemove = (index: number) => {
    onRootsChange(roots.filter((_, i) => i !== index));
  };

  const handleEdit = (index: number, field: keyof WordRoot, value: string) => {
    const updated = [...roots];
    updated[index] = { ...updated[index], [field]: value };
    onRootsChange(updated);
  };

  const handleAdd = () => {
    if (newRoot.word.trim() && newRoot.meaning.trim()) {
      onRootsChange([...roots, { ...newRoot }]);
      setNewRoot({ word: '', meaning: '', origin: '' });
    }
  };

  return (
    <div className="word-root-editor">
      <h2>Word Roots</h2>
      <p className="subtitle">Edit, add, or remove word roots before generating names</p>

      <div className="roots-list">
        {roots.map((root, index) => (
          <div key={index} className="root-item">
            <input
              type="text"
              value={root.word}
              onChange={(e) => handleEdit(index, 'word', e.target.value)}
              placeholder="Word"
              className="root-word"
            />
            <input
              type="text"
              value={root.meaning}
              onChange={(e) => handleEdit(index, 'meaning', e.target.value)}
              placeholder="Meaning"
              className="root-meaning"
            />
            <input
              type="text"
              value={root.origin || ''}
              onChange={(e) => handleEdit(index, 'origin', e.target.value)}
              placeholder="Origin"
              className="root-origin"
            />
            <button
              type="button"
              onClick={() => handleRemove(index)}
              className="btn-remove"
            >
              Remove
            </button>
          </div>
        ))}
      </div>

      <div className="add-root">
        <h3>Add New Root</h3>
        <div className="root-item">
          <input
            type="text"
            value={newRoot.word}
            onChange={(e) => setNewRoot((prev) => ({ ...prev, word: e.target.value }))}
            placeholder="Word"
            className="root-word"
          />
          <input
            type="text"
            value={newRoot.meaning}
            onChange={(e) => setNewRoot((prev) => ({ ...prev, meaning: e.target.value }))}
            placeholder="Meaning"
            className="root-meaning"
          />
          <input
            type="text"
            value={newRoot.origin || ''}
            onChange={(e) => setNewRoot((prev) => ({ ...prev, origin: e.target.value }))}
            placeholder="Origin"
            className="root-origin"
          />
          <button type="button" onClick={handleAdd} className="btn-add">
            Add
          </button>
        </div>
      </div>

      <button
        type="button"
        onClick={onGenerateNames}
        disabled={loading || roots.length === 0}
        className="btn-primary"
      >
        {loading ? 'Generating Names...' : 'Generate Company Names'}
      </button>
    </div>
  );
}
