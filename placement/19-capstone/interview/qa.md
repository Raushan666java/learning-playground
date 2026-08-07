# Capstone Projects Interview Questions

## Q1: How should you structure a capstone AI project?
**A**: Follow the ML lifecycle: problem definition → data collection/cleaning → EDA → modeling → evaluation → deployment → monitoring. Document each phase. Use project management tools (GitHub Projects, Notion) and maintain a project README with clear goals and results.

## Q2: What makes a capstone project stand out?
**A**: Real-world data, measurable impact metrics, end-to-end deployment (not just notebook), clean code with tests, thoughtful failure analysis, and clear documentation. Bonus: user feedback or A/B test results showing real improvement.

## Q3: How do you choose a capstone topic?
**A**: Pick a problem you're passionate about with available data. Ensure it's complex enough to show skills but scoped to finish in 2-4 weeks. Validate feasibility: can you get the data? Can you measure success? Is the baseline reasonable?

## Q4: How do you deploy a capstone project for demo?
**A**: Use Streamlit/Gradio for quick UI, deploy on Hugging Face Spaces or Render. Add a simple API with FastAPI. Include usage examples and a demo video. Ensure it works offline and include a Dockerfile for reproducibility.

## Q5: What should be in a capstone project README?
**A**: Problem statement, dataset description, methodology, results with metrics, deployment link, how to run locally, tech stack, challenges faced, future work. Include architecture diagram and sample outputs. Keep it concise but comprehensive.

## Q6: How do you handle limited data for a capstone?
**A**: Use public datasets (Kaggle, Hugging Face), data augmentation, transfer learning, synthetic data generation, or few-shot learning. Clearly state data limitations and how they affect results. Use baselines to benchmark improvement.

## Q7: How do you present a capstone in an interview?
**A**: Start with the problem and why it matters. Walk through your approach (2 min), highlight key insights from EDA, show the model results, then discuss deployment and impact. End with lessons learned and what you'd do differently.

## Q8: What evaluation strategy should a capstone include?
**A**: Multiple metrics relevant to the problem, cross-validation, error analysis, baseline comparisons, ablation studies (what happens if you remove X?), and testing on edge cases. Include both quantitative metrics and qualitative examples.

## Q9: How do you make a capstone reproducible?
**A**: Pin all dependency versions in requirements.txt, use seed everywhere, include a setup script, document environment setup, version data with DVC or include sample data, and provide a Dockerfile. Running one command should reproduce results.

## Q10: What common mistakes do capstone projects make?
**A**: Overfitting to a single metric, no error analysis, data leakage between train/test, no baseline comparison, deploying without testing, poor documentation, and choosing a topic too broad to complete well. Fix these to stand out.

## Practice Checklist
- [ ] Can define a capstone problem statement
- [ ] Can build an end-to-end ML pipeline
- [ ] Can deploy with FastAPI + Docker
- [ ] Can write a compelling project README
- [ ] Can present technical work in interviews
