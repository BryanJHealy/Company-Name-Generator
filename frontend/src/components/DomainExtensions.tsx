import type { DomainResult } from '../types';

interface Props {
  domains: DomainResult[];
  maxPrice: number;
}

export function DomainExtensions({ domains, maxPrice }: Props) {
  const filteredDomains = domains.filter(
    (d) => d.available && (d.price === undefined || d.price <= maxPrice)
  );

  if (filteredDomains.length === 0) {
    return <span className="no-domains">No available domains</span>;
  }

  return (
    <div className="domain-extensions">
      {filteredDomains.map((domain) => (
        <span
          key={domain.extension}
          className={`domain-badge ${domain.available ? 'available' : 'unavailable'}`}
        >
          {domain.extension}
          {domain.price && <span className="price">${domain.price}</span>}
        </span>
      ))}
    </div>
  );
}
