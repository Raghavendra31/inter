class AdmissionStatusData {
  final String admissionNumber;
  final String studentName;
  final String classApplied;
  final String status;
  final String statusUpdatedOn;
  final String remarks;

  AdmissionStatusData({
    required this.admissionNumber,
    required this.studentName,
    required this.classApplied,
    required this.status,
    required this.statusUpdatedOn,
    required this.remarks,
  });

  factory AdmissionStatusData.fromJson(Map<String, dynamic> json) {
    return AdmissionStatusData(
      admissionNumber: json['id'].toString(),
      studentName: json['full_name'] ?? '',
      classApplied: json['class_applied'] ?? '',
      status: json['status'] ?? '',
      statusUpdatedOn: json['created_at'] ?? '',
      remarks: '', // you can add later if backend sends
    );
  }
}