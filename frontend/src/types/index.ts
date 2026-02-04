export interface CompanyInput {
  description?: string;
  vision?: string;
  target_markets?: string[];
  tech_stack?: string[];
  themes?: string[];
  associated_words: string[];
  favorite_media?: string[];
  desired_perception?: string;
}

export interface WordRoot {
  word: string;
  meaning: string;
  origin?: string;
}

export interface NameGenerationConfig {
  min_syllables: number;
  max_syllables: number;
  min_length: number;
  max_length: number;
  include_gibberish: boolean;
  gibberish_style?: 'playful' | 'professional' | 'tech-y';
}

export interface DomainResult {
  extension: string;
  available: boolean;
  price?: number;
}

export interface NameDomainResult {
  name: string;
  domains: DomainResult[];
}

export interface ExistingCompany {
  name: string;
  description?: string;
  url?: string;
  industry?: string;
}

export interface NameSearchResult {
  name: string;
  existing_companies: ExistingCompany[];
  similarity_score: number;
}

export interface CandidateName {
  name: string;
  domains: DomainResult[];
  similarity_score?: number;
  existing_companies: ExistingCompany[];
  searched: boolean;
}

export interface DomainConfig {
  extensions: string[];
  max_price: number;
}

export interface SearchConfig {
  limit: number;
  similarity_threshold: number;
}
