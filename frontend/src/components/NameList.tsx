import type { CandidateName } from '../types';
import { DomainExtensions } from './DomainExtensions';

interface Props {
  names: CandidateName[];
  maxPrice: number;
  similarityThreshold: number;
  onSearchCompanies: () => void;
  searchLoading: boolean;
  domainsLoading: boolean;
}

type SortField = 'name' | 'similarity' | 'price';

export function NameList({
  names,
  maxPrice,
  similarityThreshold,
  onSearchCompanies,
  searchLoading,
  domainsLoading,
}: Props) {
  const getSortedNames = (field: SortField): CandidateName[] => {
    return [...names].sort((a, b) => {
      switch (field) {
        case 'name':
          return a.name.localeCompare(b.name);
        case 'similarity':
          return (a.similarity_score ?? 0) - (b.similarity_score ?? 0);
        case 'price': {
          const aMinPrice = Math.min(
            ...a.domains.filter((d) => d.available && d.price).map((d) => d.price!)
          );
          const bMinPrice = Math.min(
            ...b.domains.filter((d) => d.available && d.price).map((d) => d.price!)
          );
          return (aMinPrice || Infinity) - (bMinPrice || Infinity);
        }
        default:
          return 0;
      }
    });
  };

  const sortedNames = getSortedNames('similarity');
  const hasSearchedNames = names.some((n) => n.searched);

  const getSimilarityClass = (score?: number) => {
    if (score === undefined) return '';
    if (score >= similarityThreshold) return 'high-risk';
    if (score >= similarityThreshold * 0.7) return 'medium-risk';
    return 'low-risk';
  };

  if (names.length === 0) {
    return null;
  }

  return (
    <div className="name-list">
      <div className="name-list-header">
        <h2>Generated Names ({names.length})</h2>
        <button
          type="button"
          onClick={onSearchCompanies}
          disabled={searchLoading || domainsLoading}
          className="btn-secondary"
        >
          {searchLoading ? 'Searching...' : 'Search for Existing Companies'}
        </button>
      </div>

      {domainsLoading && (
        <div className="loading-banner">Checking domain availability...</div>
      )}

      <table className="names-table">
        <thead>
          <tr>
            <th>Name</th>
            <th>Available Domains</th>
            {hasSearchedNames && <th>Similarity Score</th>}
            {hasSearchedNames && <th>Status</th>}
          </tr>
        </thead>
        <tbody>
          {sortedNames.map((candidate) => {
            const isHighRisk =
              candidate.similarity_score !== undefined &&
              candidate.similarity_score >= similarityThreshold;

            return (
              <tr
                key={candidate.name}
                className={isHighRisk ? 'high-risk-row' : ''}
              >
                <td className="name-cell">{candidate.name}</td>
                <td>
                  <DomainExtensions domains={candidate.domains} maxPrice={maxPrice} />
                </td>
                {hasSearchedNames && (
                  <td className={`score-cell ${getSimilarityClass(candidate.similarity_score)}`}>
                    {candidate.searched
                      ? candidate.similarity_score !== undefined
                        ? (candidate.similarity_score * 100).toFixed(1) + '%'
                        : 'N/A'
                      : '-'}
                  </td>
                )}
                {hasSearchedNames && (
                  <td>
                    {candidate.searched ? (
                      isHighRisk ? (
                        <span className="status-badge danger">High Risk</span>
                      ) : (
                        <span className="status-badge success">Available</span>
                      )
                    ) : (
                      <span className="status-badge neutral">Not Searched</span>
                    )}
                  </td>
                )}
              </tr>
            );
          })}
        </tbody>
      </table>

      {hasSearchedNames && (
        <div className="legend">
          <span className="legend-item low-risk">Low Risk (&lt;{(similarityThreshold * 0.7 * 100).toFixed(0)}%)</span>
          <span className="legend-item medium-risk">Medium Risk</span>
          <span className="legend-item high-risk">High Risk (&gt;{(similarityThreshold * 100).toFixed(0)}%)</span>
        </div>
      )}
    </div>
  );
}
