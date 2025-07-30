export default {
  template: `
    <div class="container mt-4">
      <h2>Quiz Report</h2>
      <div v-if="!report && !error">Loading...</div>
      <div v-if="error" class="text-danger">{{ error }}</div>
      <div v-if="report">
        <p><strong>Quiz Name:</strong> {{ report.quiz_name }}</p>
        <p><strong>Status:</strong> {{ report.status }}</p>
        <p><strong>Score:</strong> {{ report.score }}</p>
        <p><strong>Remarks:</strong> {{ report.remarks || "No remarks added." }}</p>
      </div>
    </div>
  `,
  data() {
    return {
      report: null,
      error: ''
    };
  },
  mounted() {
    const quizId = this.$route.params.quiz_id;

    fetch(`/api/report_card/${quizId}`, {
      method: 'GET',
      headers: {
        'Authentication-Token': localStorage.getItem('auth_token')
      }
    })
    .then(response => {
      if (!response.ok) throw new Error("Report not found.");
      return response.json();
    })
    .then(data => {
      this.report = data;
    })
    .catch(err => {
      console.error(err);
      this.error = "Unable to load report.";
    });
  }
};
