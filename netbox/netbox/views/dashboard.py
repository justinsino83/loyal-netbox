"""
NetBox Dashboard Data View
Serves as a simple JSON endpoint for the dashboard
"""
from django.http import JsonResponse, HttpResponse
from django.views import View
from django.views.generic import TemplateView
from dcim.models import Site, Region, Rack, Location, Device, Manufacturer, Platform, DeviceType, DeviceRole
from ipam.models import Prefix, VLAN, VLANGroup, IPAddress, VRF, Aggregate
from tenancy.models import Tenant, TenantGroup
from virtualization.models import Cluster, VirtualMachine, ClusterType, ClusterGroup
from circuits.models import Provider, CircuitType, Circuit
from extras.models import Tag


class DashboardView(TemplateView):
    template_name = 'netbox/dashboard.html'
    title = '数据看板'
    
dashboard_page = DashboardView.as_view()

class DashboardData(View):
    def get(self, request):
        data = {
            'dcim': {
                'sites': {
                    'total': Site.objects.count(),
                    'active': Site.objects.filter(status='active').count(),
                    'planned': Site.objects.filter(status='planned').count(),
                    'reserved': Site.objects.filter(status='reserved').count(),
                    'deprecated': Site.objects.filter(status='deprecated').count(),
                },
                'regions': Region.objects.count(),
                'locations': Location.objects.count(),
                'racks': Rack.objects.count(),
                'devices': {
                    'total': Device.objects.count(),
                    'by_status': {},
                    'by_role': {},
                    'by_manufacturer': {},
                },
                'device_types': DeviceType.objects.count(),
                'device_roles': DeviceRole.objects.count(),
                'manufacturers': Manufacturer.objects.count(),
                'platforms': Platform.objects.count(),
            },
            'ipam': {
                'prefixes': Prefix.objects.count(),
                'prefixes_ipv4': 0,
                'prefixes_ipv6': 0,
                'vlans': VLAN.objects.count(),
                'vlan_groups': VLANGroup.objects.count(),
                'ip_addresses': IPAddress.objects.count(),
                'ip_addresses_assigned': 0,
                'ip_addresses_available': 0,
                'vrfs': VRF.objects.count(),
                'aggregates': Aggregate.objects.count(),
            },
            'tenancy': {
                'tenants': Tenant.objects.count(),
                'tenant_groups': TenantGroup.objects.count(),
            },
            'virtualization': {
                'clusters': Cluster.objects.count(),
                'cluster_groups': ClusterGroup.objects.count(),
                'cluster_types': ClusterType.objects.count(),
                'virtual_machines': VirtualMachine.objects.count(),
                'vms_running': VirtualMachine.objects.filter(status='running').count(),
                'vms_stopped': VirtualMachine.objects.filter(status='stopped').count(),
            },
            'circuits': {
                'providers': Provider.objects.count(),
                'circuit_types': CircuitType.objects.count(),
                'circuits': Circuit.objects.count(),
            },
            'extras': {
                'tags': Tag.objects.count(),
            }
        }
        
        # Device by status
        for status_val in ['active', 'planned', 'offline', 'failed', 'inventory', 'decommissioning']:
            count = Device.objects.filter(status=status_val).count()
            if count > 0:
                data['dcim']['devices']['by_status'][status_val] = count
        
        # Device by role
        for role in DeviceRole.objects.all():
            count = Device.objects.filter(device_role=role).count()
            if count > 0:
                data['dcim']['devices']['by_role'][role.name] = count
        
        # Device by manufacturer
        for mfr in Manufacturer.objects.all():
            count = Device.objects.filter(device_type__manufacturer=mfr).count()
            if count > 0:
                data['dcim']['devices']['by_manufacturer'][mfr.name] = count
        
        return JsonResponse(data)

dashboard_data = DashboardData.as_view()
