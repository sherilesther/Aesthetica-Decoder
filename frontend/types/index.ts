export interface AestheticResult {
  name: string
  confidence: number
  explanation: string
  historical_context: string
  cultural_signals: string[]
}

export interface AnalysisResponse {
  aesthetics: AestheticResult[]
  segmentation_mask?: string
  processing_time: number
}

export interface AestheticInfo {
  name: string
  explanation: string
}

